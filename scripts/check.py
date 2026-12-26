"""Check the skill package or emit a single self-contained, ungraded case."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'SKILL.md'
REFERENCES = ROOT / 'references'
EVALS = ROOT / 'evals/evals.json'


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check_skill(text):
    header = re.match(r'---\n(.+?)\n---\n(.*)', text, re.S)
    require(header and header[2].strip(), 'SKILL.md: expected YAML frontmatter and instructions')
    meta = yaml.safe_load(header[1])
    require(isinstance(meta, dict), 'SKILL.md: expected a YAML mapping')
    name = meta.get('name')
    require(nonempty(name) and len(name) <= 64 and re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name),
            'SKILL.md: invalid skill name')
    description = meta.get('description')
    require(nonempty(description) and len(description) <= 1024, 'SKILL.md: invalid description')
    require(meta.get('license') == 'MIT' and (ROOT / 'LICENSE').is_file(), 'Expected MIT license')
    return name


def check_cases(name):
    data = json.loads(EVALS.read_text(encoding='utf-8'))
    require(data.get('skill_name') == name, 'evals.json: skill_name must match SKILL.md')
    cases = {}
    for case in data['evals']:
        key = case.get('id')
        require(type(key) is int and key > 0 and key not in cases, f'Invalid or duplicate case id {key}')
        for field in ('prompt', 'expected_output'):
            require(nonempty(case.get(field)), f'Case {key}: missing {field}')
        require(isinstance(case.get('files'), list), f'Case {key}: expected a files array')
        cases[key] = case
    require(cases, 'evals.json: no cases')
    return cases


def check_links(path, text):
    # Repository convention: inline relative links and simple heading fragments.
    for href in re.findall(r'\]\(([^)\s]+)\)', text):
        url = urlsplit(href)
        if url.scheme in ('https', 'http', 'mailto'):
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        error = f'{path.relative_to(ROOT)}: broken local link {href}'
        require(target.is_relative_to(ROOT) and target.exists(), error)
        if url.fragment:
            headings = re.findall(r'^#+\s+(.+)$', target.read_text(encoding='utf-8'), re.M)
            slugs = {re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-') for title in headings}
            require(unquote(url.fragment) in slugs, error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', type=int, help='print only the runtime instructions and one prompt')
    args = parser.parse_args()
    skill = SKILL.read_text(encoding='utf-8')
    name = check_skill(skill)
    cases = check_cases(name)
    if args.case is not None:
        require(args.case in cases, f'Unknown case {args.case}')
        case = cases[args.case]
        require(not case['files'], 'Only text-only cases can be exported')
        print(skill)
        for filename in ('audit-matrix.md', 'document-patterns.md', 'fix-verification.md'):
            print((REFERENCES / filename).read_text(encoding='utf-8'))
        print('\n## 用户请求\n\n' + case['prompt'])
        return

    docs = [SKILL, ROOT / 'CONTRIBUTING.md', *REFERENCES.glob('*.md')]
    for filename in ('README.md', 'README.en.md'):
        path = ROOT / filename
        docs.append(path)
        text = path.read_text(encoding='utf-8')
        require(f'--skill {name}' in text, f'{filename}: check install command')
        count = re.search(r'\[(\d+) [^\]]+\]\(evals/evals\.json\)', text)
        require(count and int(count[1]) == len(cases), f'{filename}: check evaluation count')
    for path in docs:
        check_links(path, path.read_text(encoding='utf-8'))
    print(f'OK: {name}, {len(docs)} Markdown files, {len(cases)} case definitions (static checks only)')


if __name__ == '__main__':
    main()
