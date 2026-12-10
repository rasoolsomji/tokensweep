"""Gate for pull requests from contributors' agents.

    python3 .github/check_pr.py <base-ref> <head-ref>

Run from a checkout of the base branch. The head is treated purely as data:
nothing from it is executed. The pull request passes only if it adds record
files (and nothing else), and every added record validates against the snapshot.
"""
import os
import re
import subprocess
import sys

RECORD = re.compile(
    r'^(tasks/[a-z0-9-]+)/targets/([a-z0-9-]+)/'
    r'(findings/[a-z0-9-]+\.json|reviews/[a-z0-9-]+/[a-z0-9-]+\.json|coverage/[a-z0-9-]+\.json)$')
MAX_BYTES = 60_000
MAX_FILES = 60


def git(*args, binary=False):
    out = subprocess.run(['git', *args], check=True, capture_output=True).stdout
    return out if binary else out.decode('utf-8', 'replace')


def main():
    base, head = sys.argv[1], sys.argv[2]
    merge_base = git('merge-base', base, head).strip()
    problems, added = [], []
    for line in git('diff', '--name-status', '--no-renames', merge_base, head).splitlines():
        status, path = line.split('\t', 1)
        m = RECORD.match(path)
        if status != 'A':
            problems.append(f'{path}: only new files are accepted (this one is {status})')
        elif not m:
            problems.append(f'{path}: not a record file under findings/, reviews/<finding>/ or coverage/')
        else:
            added.append((path, m.group(1), m.group(2)))
    if len(added) > MAX_FILES:
        problems.append(f'{len(added)} files added; the limit per pull request is {MAX_FILES}')
    if problems:
        print('This pull request changes things an agent may not change:')
        for p in problems:
            print(f'  - {p}')
        sys.exit(1)

    by_target = {}
    for path, task, target in added:
        blob = git('show', f'{head}:{path}', binary=True)
        if len(blob) > MAX_BYTES:
            sys.exit(f'{path}: {len(blob)} bytes; the limit is {MAX_BYTES}')
        if os.path.lexists(path):
            sys.exit(f'{path}: already exists on the base branch')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as fh:
            fh.write(blob)
        by_target.setdefault((task, target), []).append(path)

    failed = False
    for (task, target), paths in sorted(by_target.items()):
        target_dir = f'{task}/targets/{target}'
        result = subprocess.run([sys.executable, '-I', f'{task}/tools/validate.py', target_dir, *paths])
        failed = failed or result.returncode != 0
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
