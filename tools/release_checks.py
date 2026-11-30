#!/usr/bin/env python3
"""Verify the preserved native snapshot and maintain explicit release checksums."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def check_list(root, manifest):
    errors = []
    count = 0
    for line in manifest.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        expected, relative = line.split('  ', 1)
        path = root/relative
        if not path.is_file():
            errors.append(f'Missing: {relative}')
        elif digest(path) != expected:
            errors.append(f'Changed: {relative}')
        count += 1
    return count, errors


def write_manifest(root):
    output = root/'releases/SHA256SUMS'
    files = sorted(p for p in root.rglob('*') if p.is_file()
                   and '.git' not in p.relative_to(root).parts
                   and '__pycache__' not in p.relative_to(root).parts
                   and p.suffix not in {'.pyc', '.pyo'}
                   and p != output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text('\n'.join(digest(p)+'  '+p.relative_to(root).as_posix() for p in files)+'\n', encoding='utf-8')
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--verify-native', action='store_true')
    parser.add_argument('--write-manifest', action='store_true')
    parser.add_argument('--verify-manifest', action='store_true')
    args = parser.parse_args()
    if not any([args.verify_native, args.write_manifest, args.verify_manifest]):
        parser.error('Choose --verify-native, --write-manifest or --verify-manifest')
    for enabled, relative in [(args.verify_native, 'releases/native_files.sha256'),
                              (args.verify_manifest, 'releases/SHA256SUMS')]:
        if enabled:
            manifest = args.root/relative
            if not manifest.is_file():
                raise SystemExit(f'Missing manifest: {relative}')
            count, errors = check_list(args.root, manifest)
            if errors:
                raise SystemExit('\n'.join(errors))
            print(f'Verified {count} files: {relative}')
    if args.write_manifest:
        print(f'Wrote {write_manifest(args.root)} checksums to releases/SHA256SUMS')


if __name__ == '__main__':
    main()
