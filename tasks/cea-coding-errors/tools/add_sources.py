"""Maintainer tool: snapshot the public Google Sheets that a target cites, so that
entered values can be checked against where they came from.

    python3 add_sources.py <target-dir> [--max-mb 25] [--max-tab-cells 40000]

Finds every Google Sheets link in the target's cells and notes, downloads each
workbook that is public, and writes <target-dir>/sources/<id>/snapshot/ in the same
form as the target's own snapshot, plus <target-dir>/sources/README.md as an index.
Existing source folders are left alone, and a workbook that another target already
holds as a source is copied from there.
"""
import argparse
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fetch
import workbook

LINK = re.compile(r'https://docs\.google\.com/spreadsheets/d/([A-Za-z0-9_-]{20,})')
GID_LINK = re.compile(r'https://docs\.google\.com/spreadsheets/d/([A-Za-z0-9_-]{20,})[^\s"]*?gid=([0-9]+)')


def tab_for_gid(sheet_id, gid, folder):
    """Which tab a link's gid points at: download that tab as CSV and find the tab
    whose text cells it shares most."""
    import csv
    import io
    try:
        text = fetch.get(f'{fetch.sheet_url(sheet_id)}/export?format=csv&gid={gid}', limit=400_000)[0].decode('utf-8', 'replace')
    except OSError:
        return None
    words = set()
    for i, row in enumerate(csv.reader(io.StringIO(text))):
        if i >= 60:
            break
        words.update(' '.join(c.split()) for c in row if len(c.strip()) > 3 and not c.strip().replace('.', '').replace(',', '').replace('-', '').isdigit())
    if not words:
        return None
    _, tabs = workbook.load(folder)
    best, score = None, 0
    for name, cells in tabs.items():
        have = {' '.join(str(c['v']).split()) for ref, c in cells.items()
                if c['t'] == 's' and int(re.sub(r'[A-Z]+', '', ref)) <= 60}
        overlap = len(words & have)
        if overlap > score:
            best, score = name, overlap
    return best if score >= max(3, len(words) // 3) else None


def held_elsewhere(target, sheet_id):
    """The snapshot another target already has of this workbook as a source, if any. Copying it
    keeps the two identical, so that git stores the contents once."""
    for path in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(target)), '*', 'sources', sheet_id[:10], 'snapshot'))):
        if not os.path.abspath(path).startswith(os.path.abspath(target) + os.sep):
            return path
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target_dir')
    ap.add_argument('--max-mb', type=float, default=25)
    ap.add_argument('--max-tab-cells', type=int, default=40000)
    args = ap.parse_args()
    target = args.target_dir.rstrip('/')
    meta, tabs = workbook.load(target)
    notes = workbook.load_notes(target)
    own = LINK.search(meta.get('source') or '')
    cited, gids = {}, {}
    for tab, cells in tabs.items():
        for ref, cell in cells.items():
            for text in (cell.get('link') or '', cell['f'] or '', notes.get(tab, {}).get(ref, ''),
                         cell['v'] if isinstance(cell['v'], str) else ''):
                for m in LINK.finditer(text):
                    cited.setdefault(m.group(1), []).append(f'{tab}!{ref}')
                for m in GID_LINK.finditer(text):
                    gids.setdefault(m.group(1), set()).add(m.group(2))
    if own:
        cited.pop(own.group(1), None)

    root = os.path.join(target, 'sources')
    os.makedirs(root, exist_ok=True)
    rows, skipped = [], []
    for sheet_id in sorted(cited):
        folder = os.path.join(root, sheet_id[:10])
        url = fetch.sheet_url(sheet_id)
        if not os.path.exists(os.path.join(folder, 'snapshot', 'meta.json')):
            held = held_elsewhere(target, sheet_id)
            if held:
                shutil.copytree(held, os.path.join(folder, 'snapshot'))
        if not os.path.exists(os.path.join(folder, 'snapshot', 'meta.json')):
            try:
                data, title = fetch.workbook(sheet_id)
            except (OSError, ValueError) as e:
                skipped.append((url, f'could not be downloaded ({e})'))
                continue
            if len(data) > args.max_mb * 1e6:
                skipped.append((url, f'too large to include ({len(data) / 1e6:.0f} MB)'))
                continue
            os.makedirs(folder, exist_ok=True)
            book = os.path.join(folder, 'workbook.xlsx')
            with open(book, 'wb') as fh:
                fh.write(data)
            result = subprocess.run([sys.executable, os.path.join(HERE, 'snapshot.py'), book, folder, '--source', url,
                                     '--title', title],
                                    capture_output=True, text=True)
            os.remove(book)
            if result.returncode != 0:
                skipped.append((url, 'could not be read'))
                continue
        meta_path = os.path.join(folder, 'snapshot', 'meta.json')
        with open(meta_path, encoding='utf-8') as fh:
            smeta = json.load(fh)
        big = [t for t in smeta['tabs'] if t['cells'] > args.max_tab_cells]
        if big:
            for t in big:
                for sub, ext in (('cells', '.tsv'), ('view', '.md'), ('notes', '.md')):
                    path = os.path.join(folder, 'snapshot', sub, t['file'] + ext)
                    if os.path.exists(path):
                        os.remove(path)
            smeta['tabs'] = [t for t in smeta['tabs'] if t not in big]
            smeta['omitted_tabs'] = smeta.get('omitted_tabs', []) + [f'{t["name"]} ({t["cells"]} cells)' for t in big]
            with open(meta_path, 'w', encoding='utf-8') as fh:
                json.dump(smeta, fh, indent=2)
                fh.write('\n')
        for view in glob.glob(os.path.join(folder, 'snapshot', 'view', '*.md')):
            if os.path.getsize(view) > 300_000:
                os.remove(view)
        known = smeta.setdefault('gids', {})
        for gid in sorted(gids.get(sheet_id, ())):
            if gid not in known:
                known[gid] = tab_for_gid(sheet_id, gid, folder)
        if not smeta.get('fetched'):
            smeta['fetched'] = datetime.date.today().isoformat()
        with open(meta_path, 'w', encoding='utf-8') as fh:
            json.dump(smeta, fh, indent=2)
            fh.write('\n')
        tab_list = ', '.join(f'{t["name"]} ({t["cells"]})' for t in smeta['tabs'])
        mapped = ', '.join(f'gid {g} is "{t}"' for g, t in known.items() if t)
        if mapped:
            tab_list += '. Links: ' + mapped
        if smeta.get('omitted_tabs'):
            tab_list += '. Left out as too large: ' + ', '.join(smeta['omitted_tabs'])
        refs = sorted(set(cited[sheet_id]))
        where = ', '.join(refs[:6]) + (f' and {len(refs) - 6} more' if len(refs) > 6 else '')
        name = f'[{smeta["title"]}]({url})' if smeta.get('title') else url
        rows.append(f'| `{sheet_id[:10]}` | {name} | {tab_list[:1200]} | {where} |')

    with open(os.path.join(root, 'README.md'), 'w', encoding='utf-8') as fh:
        fh.write('# Source workbooks\n\n'
                 'Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the '
                 "target's own `snapshot/`, so the tools work on it: for example "
                 "`python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. "
                 'They are here so that an entered value can be compared with the sheet it was taken from. '
                 'They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` '
                 '(`fetched`), which may be later than the date the value was copied from it.\n\n'
                 '| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |\n|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
        if skipped:
            fh.write('\nNot included:\n\n' + '\n'.join(f'- {u}: {why}' for u, why in skipped) + '\n')
    print(f'{len(rows)} source workbook(s) indexed, {len(skipped)} skipped')


if __name__ == '__main__':
    main()
