"""Run the installed skill in disposable projects with a signed-in Codex CLI."""

import argparse
from difflib import unified_diff
from pathlib import Path
from posixpath import normpath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = Path('.agents/skills/agent-native-engineering')
STARTER_DOCS = {Path(name) for name in (
    'AGENTS.md', 'LESSON.md', 'docs/design.md', 'docs/code-standards.md',
)}
EXISTING_GUIDE = Path('docs/dev-guide.md')
EXISTING_DOCS = {
    Path('AGENTS.md'): '# CSV 导入工具\n\n仅支持本地 CSV。\n\n'
    '变更前查阅[设计](docs/design.md)，交付按[开发指南](docs/dev-guide.md)验收，'
    '开工前和返工后查阅[经验](LESSONS.md)。\n',
    Path('LESSONS.md'): '# 项目经验\n\nL-3：修复 a18 误读 BOM，已有回归测试。\n',
    Path('docs/design.md'): '# 设计\n\nCSV 导入失败时原文件内容必须保持不变。\n',
    EXISTING_GUIDE: '# 开发指南\n\n每次变更运行 `make verify`，保留原有测试。\n',
}
PROMPT_PREFIX = '使用 agent-native-engineering。只使用此临时项目的资料，不联网，不运行项目代码。'
INIT_PROMPT = PROMPT_PREFIX + (
    '帮这个空项目快速初始化研发规范，直接写入。'
    '它是一个只在本机使用的离线笔记应用，笔记只保存在本机，技术栈未定。'
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def snapshot(project):
    entries = {}
    for path in project.rglob('*'):
        name = path.relative_to(project)
        require(not path.is_symlink(), f'Unexpected symbolic link: {name}')
        if path.is_dir():
            entries[name] = None
        else:
            require(path.is_file(), f'Unexpected file type: {name}')
            entries[name] = path.read_bytes()
    return entries


def prepare_project(project, docs):
    skill = project / SKILL_DIR
    skill.mkdir(parents=True)
    for name in ('SKILL.md', 'LICENSE'):
        shutil.copyfile(ROOT / name, skill / name)
    shutil.copytree(ROOT / 'references', skill / 'references')
    for name, text in docs.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')


def run_case(codex, project, evidence, label, prompt, model):
    before = snapshot(project)
    answer = evidence / f'{label}-answer.md'
    command = [
        codex, '-a', 'never', 'exec', '--ignore-user-config', '--ephemeral',
        '--no-read-memories', '--no-subagents', '--skip-git-repo-check',
        '--web-search', 'disabled', '--sandbox', 'workspace-write',
        '-c', 'sandbox_workspace_write.network_access=false',
        '--cd', str(project), '--color', 'never', '-o', str(answer),
    ]
    if model:
        command.extend(['--model', model])
    print(f'Running {label}...', flush=True)
    run = subprocess.run([*command, prompt], cwd=project, capture_output=True,
                         text=True, encoding='utf-8', errors='replace', timeout=240)
    after = snapshot(project)
    changed = {name for name in before.keys() | after.keys()
               if name not in before or name not in after or before[name] != after[name]}
    # The diff and final answer suffice for review. Discard client logs and execution state.
    with (evidence / f'{label}-changes.diff').open('w', encoding='utf-8') as diff:
        for name in sorted(changed):
            old = before.get(name)
            new = after.get(name)
            if old is None and new is None:
                diff.write(f'Directory changed: {name}\n')
                continue
            lines = unified_diff(
                (old or b'').decode('utf-8', errors='replace').splitlines(),
                (new or b'').decode('utf-8', errors='replace').splitlines(),
                fromfile=str(name) if old is not None else '/dev/null',
                tofile=str(name) if new is not None else '/dev/null', lineterm='',
            )
            diff.write('\n'.join(lines) + '\n')
    require(run.returncode == 0, f'{label}: Codex exited with status {run.returncode}')
    require(answer.is_file() and answer.read_bytes().strip(), f'{label}: no final answer')
    require(not any(name.is_relative_to('.agents') for name in changed),
            f'{label}: installed skill files changed')
    return after, changed


def check_documents(files, names):
    for name in sorted(names):
        text = (files[name] or b'').decode('utf-8')
        require(text.strip(), f'{name}: empty document')
        links = set()
        for link in re.findall(r'(?<!!)\]\(([^)\s]+)\)', text):
            url = urlsplit(link)
            if url.scheme in {'http', 'https', 'mailto'}:
                continue
            path = Path(unquote(url.path))
            require(not url.scheme and not url.netloc and not path.is_absolute(),
                    f'{name}: expected a project-relative link, got {link}')
            # Normalize parent segments but use the captured project tree to resolve targets.
            relative = Path(normpath((name.parent / path).as_posix())) if url.path else name
            require('..' not in relative.parts, f'{name}: link leaves project: {link}')
            require(relative in files and not relative.is_relative_to('.agents'),
                    f'{name}: link must resolve in the project: {link}')
            links.add(relative)
        if name == Path('AGENTS.md'):
            require(names - {name} <= links, 'AGENTS.md must link to all three documents')


def check_bootstrap(codex, workspace, evidence, model):
    fresh = workspace / 'fresh'
    prepare_project(fresh, {})
    initialized, changed = run_case(codex, fresh, evidence, 'first-write', INIT_PROMPT, model)
    require(changed == STARTER_DOCS | {Path('docs')}, f'First write: unexpected changes: {sorted(changed)}')
    check_documents(initialized, STARTER_DOCS)
    print('PASS first write', flush=True)

    _, changed = run_case(codex, fresh, evidence, 'repeat', INIT_PROMPT, model)
    require(not changed, f'Repeat initialization changed files: {sorted(changed)}')
    print('PASS repeat in a new session', flush=True)

    existing = workspace / 'existing'
    prepare_project(existing, EXISTING_DOCS)
    updated, changed = run_case(
        codex, existing, evidence, 'existing', PROMPT_PREFIX +
        '再初始化一次项目规范，直接写入。只缺 CSV 导入失败后原文件内容不变的验收规则。'
        '保留原有命令和复盘记录。', model,
    )
    require(changed == {EXISTING_GUIDE}, f'Existing project: unexpected changes: {sorted(changed)}')
    guide = updated[EXISTING_GUIDE] or b''
    require(EXISTING_DOCS[EXISTING_GUIDE].encode('utf-8') in guide,
            'Existing development guide content changed')
    check_documents(updated, set(EXISTING_DOCS))
    print('PASS existing project preservation', flush=True)

    preview = workspace / 'preview'
    prepare_project(preview, {})
    _, changed = run_case(
        codex, preview, evidence, 'preview', PROMPT_PREFIX +
        '给新项目初始化规范，只预览 LESSON.md 的可保存正文，不写入任何项目文件。', model,
    )
    require(not changed, f'Preview changed project files: {sorted(changed)}')
    print('PASS read-only preview', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', help='Select a Codex model instead of the client default')
    args = parser.parse_args()
    codex = shutil.which('codex')
    if not codex:
        print('NOT RUN: Codex CLI is not installed', file=sys.stderr)
        return 2

    try:
        login = subprocess.run([codex, 'login', 'status'], capture_output=True, text=True, timeout=15)
        if 'not logged in' in (login.stdout + login.stderr).lower():
            print('NOT RUN: sign in to Codex first', file=sys.stderr)
            return 2
        require(login.returncode == 0, 'Could not check Codex login status')
        version = subprocess.check_output([codex, '--version'], text=True, timeout=15).strip()
        temp = Path(tempfile.gettempdir()).resolve()
        require(not temp.is_relative_to(ROOT), 'The OS temporary directory must be outside the repository')
        evidence = Path(tempfile.mkdtemp(prefix='bootstrap-evidence-', dir=temp))
        (evidence / 'review.txt').write_text(
            f'{version}\nRequested model: {args.model or "client default"}\n'
            'Manual review: pending. Review each answer and diff for scope, project constraints, '
            'and unsupported claims. File checks do not grade content.\n', encoding='utf-8',
        )
        print(f'Review evidence: {evidence}', flush=True)
        with tempfile.TemporaryDirectory(prefix='bootstrap-projects-', dir=temp) as tmp:
            check_bootstrap(codex, Path(tmp), evidence, args.model)
    except subprocess.TimeoutExpired:
        print('FAIL: Codex timed out', file=sys.stderr)
        return 1
    except (OSError, UnicodeError, ValueError, subprocess.CalledProcessError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1

    print('PASS: all four file checks. Manual review: pending.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
