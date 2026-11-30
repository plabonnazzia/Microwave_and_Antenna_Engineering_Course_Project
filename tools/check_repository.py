#!/usr/bin/env python3
"""Check configuration, macro source, artwork and repository references."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote
from build_projects import validate

ROOT = Path(__file__).resolve().parents[1]
PROJECT_NAMES = ['01_Rectangular_Patch', '02_E_Shaped_Patch', '03_Triple_Slot_Patch']


def decoded_macro_lines(text):
    """Read direct VBA and decode literal history lines, ignoring full-line comments."""
    result = []
    pattern = re.compile(r'^\s*hst\s*=\s*(?:hst\s*&\s*vbCrLf\s*&\s*)?"((?:[^"]|"")*)"\s*$', re.I)
    for line in text.splitlines():
        if line.lstrip().startswith("'"):
            continue
        match = pattern.match(line)
        result.append(match.group(1).replace('""', '"') if match else line)
    return '\n'.join(result)


def macro_errors(text):
    errors = []
    source = decoded_macro_lines(text)
    if not re.search(r'^\s*With\s+DiscretePort\s*$', source, re.I | re.M):
        errors.append('Missing discrete-port definition')
    if re.search(r'^\s*With\s+Port\s*$', source, re.I | re.M):
        errors.append('Unexpected waveguide-port definition')
    if len(re.findall(r'^\s*Sub\s+Main\s*(?:\(\s*\))?\s*$', source, re.I | re.M)) != 1:
        errors.append('Expected one Main procedure')
    if len(re.findall(r'^\s*End\s+Sub\s*$', source, re.I | re.M)) != 1:
        errors.append('Expected one End Sub')
    for number, line in enumerate(text.splitlines(), 1):
        if not line.lstrip().startswith("'") and line.count('"') % 2:
            errors.append(f'Unbalanced string quotes at line {number}')
    return errors


def check(root):
    root = Path(root)
    errors = []
    for name in PROJECT_NAMES:
        folder = root/name
        try:
            validate(json.loads((folder/'config/design.json').read_text(encoding='utf-8-sig')))
            for required in ['README.md', 'macros/build_antenna.mcs', 'figures/geometry.svg',
                             'config/parameters.csv', 'models/README.md', 'results/README.md']:
                if not (folder/required).is_file():
                    errors.append(f'{name}: missing {required}')
        except (ValueError, OSError, KeyError, TypeError) as exc:
            errors.append(f'{name}: {exc}')
        for file in sorted((folder/'macros').glob('*.mcs')):
            try:
                errors.extend(f'{file.relative_to(root)}: {message}' for message in macro_errors(file.read_text(encoding='utf-8-sig')))
            except OSError as exc:
                errors.append(str(exc))
    for file in root.rglob('*.svg'):
        if '.git' in file.parts:
            continue
        try:
            ET.parse(file)
        except (ET.ParseError, OSError) as exc:
            errors.append(f'{file.relative_to(root)}: {exc}')
    for file in root.rglob('*.md'):
        if '.git' in file.parts:
            continue
        text = file.read_text(encoding='utf-8-sig')
        for link in re.findall(r'\]\((<[^>]+>|[^)]+)\)', text):
            link = link.strip().strip('<>')
            if link.startswith(('https:', 'http:', '#', 'mailto:')):
                continue
            relative = unquote(link.split('#')[0])
            if relative and not (file.parent/relative).exists():
                errors.append(f'{file.relative_to(root)}: broken link {link}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    errors = check(args.root)
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Repository checks passed: configurations, macro definitions, SVG and Markdown references.')


if __name__ == '__main__':
    main()
