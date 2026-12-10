"""Turn an .xlsx export into the text snapshot that agents audit.

    python3 snapshot.py <workbook.xlsx> <target-dir> [--source URL]

Writes into <target-dir>/snapshot/:
    meta.json            hash of the workbook and list of tabs
    cells/NN-<tab>.tsv   every non-empty cell: ref, type, value, format, formula, link
    view/NN-<tab>.md     reading view: one block per row, formulas grouped by pattern
    notes/NN-<tab>.md    cell notes (only for tabs that have them)
"""
import argparse
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xlsx


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


def fmt_value(cell, digits=10):
    v, t = cell['v'], cell['t']
    if t == 'n':
        return f'{v:.{digits}g}'
    if t == 'b':
        return 'TRUE' if v else 'FALSE'
    if t == 'blank':
        return ''
    return str(v)


def esc(text):
    return text.replace('\\', '\\\\').replace('\t', '\\t').replace('\r', '').replace('\n', '\\n')


def col_ranges(cols):
    """[9,10,11,13] -> 'I:K,M'"""
    out, start, prev = [], None, None
    for c in sorted(cols):
        if start is None:
            start = prev = c
        elif c == prev + 1:
            prev = c
        else:
            out.append((start, prev))
            start = prev = c
    if start is not None:
        out.append((start, prev))
    return ','.join(xlsx.num_to_col(a) if a == b else f'{xlsx.num_to_col(a)}:{xlsx.num_to_col(b)}'
                    for a, b in out)


def short(text, limit=400):
    text = ' '.join(text.split())
    return text if len(text) <= limit else text[:limit] + '…'


def merge_labels(labels):
    """[(col, text)] -> ['E="x"', 'I:AB="-"'], joining neighbours that hold the same text."""
    out, i = [], 0
    while i < len(labels):
        j = i
        while j + 1 < len(labels) and labels[j + 1][1] == labels[i][1] and labels[j + 1][0] == labels[j][0] + 1:
            j += 1
        a, b = xlsx.num_to_col(labels[i][0]), xlsx.num_to_col(labels[j][0])
        out.append(f'{a}={labels[i][1]}' if i == j else f'{a}:{b}={labels[i][1]}')
        i = j + 1
    return out


def view_lines(sheet):
    rows = OrderedDict()
    for ref, cell in sheet['cells'].items():
        col, row = xlsx.split_ref(ref)
        rows.setdefault(row, []).append((col, ref, cell))
    lines = []
    for row in sorted(rows):
        cells = sorted(rows[row], key=lambda x: x[0])
        labels, groups = [], OrderedDict()
        for col, ref, cell in cells:
            if cell['f'] is None and cell['t'] == 's':
                if cell['v'].strip():
                    tag = ' [note]' if ref in sheet['notes'] else ''
                    labels.append((col, f'"{short(cell["v"])}"{tag}'))
            elif cell['f'] is not None:
                key = ('f', xlsx.to_r1c1(xlsx.logical(cell['f']), col, row))
                groups.setdefault(key, []).append((col, ref, cell))
            else:
                groups.setdefault(('const', cell['fmt']), []).append((col, ref, cell))
        if not labels and not groups:
            continue
        lines.append(f'[{row}] ' + ' | '.join(merge_labels(labels)) if labels else f'[{row}]')
        n_formula_groups = sum(1 for k in groups if k[0] == 'f')
        for key, members in groups.items():
            cols = col_ranges(m[0] for m in members)
            vals = ', '.join(f'{xlsx.num_to_col(c)}={short(fmt_value(cell), 40)}' for c, _, cell in members)
            fmt = members[0][2]['fmt']
            fmt_tag = f'  fmt {fmt}' if fmt else ''
            if key[0] == 'f':
                first = members[0]
                flag = f'  (pattern {list(k for k in groups if k[0] == "f").index(key) + 1} of {n_formula_groups} in this row)' if n_formula_groups > 1 else ''
                wrapped = xlsx.google_formula(first[2]['f'])
                if wrapped is not None:
                    lines.append(f'    {cols}  ={short(wrapped, 900)}   <- Google-only formula recovered from the export wrapper, as in {first[1]}; '
                                 f'the stored result is all the export keeps{flag}{fmt_tag}')
                else:
                    lines.append(f'    {cols}  ={short(first[2]["f"], 600)}   <- as written in {first[1]}{flag}{fmt_tag}')
                lines.append(f'        values: {vals}')
            else:
                lines.append(f'    {cols}  entered values: {vals}{fmt_tag}')
        data = [col for col, _, cell in cells if cell['f'] is not None or cell['t'] == 'n']
        if len(data) >= 3:
            present = {col for col, _, _ in cells}
            gaps = [c for c in range(min(data), max(data) + 1) if c not in present]
            if gaps:
                lines.append(f'    {col_ranges(gaps)}  EMPTY (no value, no formula)')
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('workbook')
    ap.add_argument('target_dir')
    ap.add_argument('--source', default=None)
    ap.add_argument('--fetched', default=None, help='date the workbook was downloaded, YYYY-MM-DD')
    args = ap.parse_args()

    wb = xlsx.load(args.workbook)
    out = os.path.join(args.target_dir, 'snapshot')
    for sub in ('cells', 'view', 'notes'):
        os.makedirs(os.path.join(out, sub), exist_ok=True)

    with open(args.workbook, 'rb') as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()

    tabs = []
    for i, sheet in enumerate(wb['sheets'], 1):
        name = f'{i:02d}-{slug(sheet["name"])}'
        cells = sheet['cells']
        ordered = sorted(cells, key=lambda r: tuple(reversed(xlsx.split_ref(r))))
        with open(os.path.join(out, 'cells', name + '.tsv'), 'w', encoding='utf-8') as fh:
            fh.write('cell\ttype\tvalue\tformat\tformula\tlink\n')
            for ref in ordered:
                c = cells[ref]
                fh.write('\t'.join([ref, c['t'], esc(fmt_value(c, 15)), esc(c['fmt'] or ''),
                                    esc('=' + c['f']) if c['f'] is not None else '',
                                    esc(c['link'] or '')]) + '\n')
        with open(os.path.join(out, 'view', name + '.md'), 'w', encoding='utf-8') as fh:
            fh.write(f'# {sheet["name"]}\n\n')
            fh.write('Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. '
                     'Cells in a row that hold the same formula (after adjusting for position) are '
                     'grouped; a row with more than one pattern is flagged. `[note]` means the cell '
                     'has a note in `notes/`.\n\n```\n')
            fh.write('\n'.join(view_lines(sheet)))
            fh.write('\n```\n')
        notes_path = os.path.join(out, 'notes', name + '.md')
        if sheet['notes']:
            with open(notes_path, 'w', encoding='utf-8') as fh:
                fh.write(f'# Notes: {sheet["name"]}\n\n')
                grouped = OrderedDict()
                for ref in sorted(sheet['notes'], key=lambda r: tuple(reversed(xlsx.split_ref(r)))):
                    grouped.setdefault(' '.join(sheet['notes'][ref].split()), []).append(ref)
                for text, refs in grouped.items():
                    also = f' [also {" ".join(refs[1:])}]' if len(refs) > 1 else ''
                    fh.write(f'- **{refs[0]}**{also}: {text}\n')
        elif os.path.exists(notes_path):
            os.remove(notes_path)
        refs = [xlsx.split_ref(r) for r in cells]
        tabs.append({'file': name, 'name': sheet['name'], 'state': sheet['state'],
                     'cells': len(cells), 'formulas': sum(1 for c in cells.values() if c['f'] is not None),
                     'last_row': max((r for _, r in refs), default=0),
                     'last_col': xlsx.num_to_col(max((c for c, _ in refs), default=1))})

    with open(os.path.join(out, 'merges.json'), 'w', encoding='utf-8') as fh:
        json.dump({s['name']: s['merges'] for s in wb['sheets'] if s['merges']}, fh, indent=0)
        fh.write('\n')

    meta = {'source': args.source, 'fetched': args.fetched, 'sha256': digest, 'tabs': tabs}
    with open(os.path.join(out, 'meta.json'), 'w', encoding='utf-8') as fh:
        json.dump(meta, fh, indent=2)
        fh.write('\n')
    print(f'snapshot {digest[:12]}: {len(tabs)} tabs, '
          f'{sum(t["cells"] for t in tabs)} cells, {sum(t["formulas"] for t in tabs)} formulas')


if __name__ == '__main__':
    main()
