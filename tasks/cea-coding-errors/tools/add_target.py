"""Maintainer tool: create a target from a public Google Sheet (or a local .xlsx).

    python3 add_target.py <target-slug> <google-sheet-url-or-id | path.xlsx> [--title T] [--publisher P]

Downloads the workbook, writes the snapshot, units and mechanical leads, checks
that recalc.py reproduces the stored values, and leaves a README.md to finish by hand.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, *args, check=True):
    result = subprocess.run([sys.executable, os.path.join(HERE, script), *args], capture_output=True, text=True)
    print(result.stdout.strip()[-1500:])
    if check and result.returncode != 0:
        sys.exit(result.stderr[-2000:] or f'{script} failed')
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('slug')
    ap.add_argument('source')
    ap.add_argument('--title', default='')
    ap.add_argument('--publisher', default='')
    args = ap.parse_args()
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', args.slug):
        sys.exit('slug must be lower-case words joined by hyphens')
    target = os.path.join(os.path.dirname(HERE), 'targets', args.slug)
    if os.path.exists(os.path.join(target, 'snapshot')):
        sys.exit(f'{target} already has a snapshot; a snapshot is never replaced in place')
    os.makedirs(os.path.join(target, 'source'), exist_ok=True)
    book = os.path.join(target, 'source', 'workbook.xlsx')

    if os.path.exists(args.source):
        with open(args.source, 'rb') as src, open(book, 'wb') as dst:
            dst.write(src.read())
        url = None
    else:
        m = re.search(r'/d/([A-Za-z0-9_-]{20,})', args.source) or re.fullmatch(r'([A-Za-z0-9_-]{20,})', args.source)
        if not m:
            sys.exit('expected a Google Sheets link, a sheet id, or a path to an .xlsx file')
        url = f'https://docs.google.com/spreadsheets/d/{m.group(1)}'
        request = urllib.request.Request(url + '/export?format=xlsx', headers={'User-Agent': 'tokensweep'})
        with urllib.request.urlopen(request, timeout=120) as response, open(book, 'wb') as dst:
            data = response.read()
            if not data.startswith(b'PK'):
                sys.exit('the download is not a workbook; is the sheet shared publicly?')
            dst.write(data)

    run('snapshot.py', book, target, '--fetched', datetime.date.today().isoformat(), *(['--source', url] if url else []))
    run('units.py', target)
    run('lint.py', target)
    recalc = run('recalc.py', target, check=False)
    for sub in ('findings', 'reviews', 'coverage'):
        os.makedirs(os.path.join(target, sub), exist_ok=True)
        open(os.path.join(target, sub, '.gitkeep'), 'a').close()

    with open(os.path.join(target, 'snapshot', 'meta.json'), encoding='utf-8') as fh:
        meta = json.load(fh)
    rows = '\n'.join(f'| {t["name"]} | {t["cells"]} cells, {t["formulas"]} formulas. TODO: role |' for t in meta['tabs'])
    readme = os.path.join(target, 'README.md')
    if not os.path.exists(readme):
        with open(readme, 'w', encoding='utf-8') as fh:
            fh.write(f'''# Target: {args.title or args.slug}

- **Publisher:** {args.publisher or 'TODO'}
- **Source:** {url or 'TODO'}
- **Snapshot:** exported as .xlsx on {datetime.date.today().isoformat()}; hash in `snapshot/meta.json`

## Orientation

| Tab | Role |
|---|---|
{rows}

**Output cells:** TODO (the cells to pass to `recalc.py --watch`).

## Things to know

- TODO: conventions, placeholders, anything an auditor would otherwise trip over.
- `recalc.py`: {recalc.stdout.strip().splitlines()[-1] if recalc.stdout.strip() else 'not run'}
''')
    print(f'\ncreated {target}\nnow finish {readme} (every TODO) before agents are pointed at it')


if __name__ == '__main__':
    main()
