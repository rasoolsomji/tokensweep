"""Split a target's tabs into audit units and write units.json.

    python3 units.py <target-dir> [--rows 30]

A unit is a run of rows in one tab, cut at section headings or blank rows so that a
table is not split. Run once per target: unit ids must not change after records exist.
Tabs without formulas are split by size alone and marked kind "data".
"""
import argparse
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('target_dir')
    ap.add_argument('--rows', type=int, default=30, help='target number of content rows per unit')
    ap.add_argument('--skip', action='append', default=[], help='tab name to leave out')
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()

    if not args.force and any(glob.glob(os.path.join(args.target_dir, d, '*.json')) for d in ('findings', 'coverage')):
        sys.exit('this target already has records that name its units; unit ids must not change under them '
                 '(--force overrides)')
    meta, tabs = workbook.load(args.target_dir)
    units = []
    for tab_meta in meta['tabs']:
        name = tab_meta['name']
        if name in args.skip or not os.path.exists(os.path.join(args.target_dir, 'snapshot', 'view', tab_meta['file'] + '.md')):
            continue
        cells = tabs[name]
        rows = {}
        for ref, cell in cells.items():
            col, row = xlsx.split_ref(ref)
            info = rows.setdefault(row, {'formulas': 0, 'numbers': 0, 'first_text': None, 'first_col': 99})
            if cell['f'] is not None:
                info['formulas'] += 1
            elif cell['t'] == 'n':
                info['numbers'] += 1
            elif cell['t'] == 's' and str(cell['v']).strip() and col < info['first_col']:
                info['first_col'], info['first_text'] = col, ' '.join(str(cell['v']).split())
        if not rows:
            continue
        has_formulas = not workbook.is_data(cells)
        limit = args.rows if has_formulas else args.rows * 20
        ordered = sorted(rows)

        def is_heading(r):
            info = rows[r]
            return info['formulas'] == 0 and info['numbers'] == 0 and info['first_text'] and info['first_col'] <= 3

        chunks, start, count, title = [], ordered[0], 0, None
        for i, r in enumerate(ordered):
            info = rows[r]
            content = info['formulas'] > 0 or info['numbers'] > 0
            after_gap = i > 0 and r > ordered[i - 1] + 1
            cut = count >= limit and (is_heading(r) or after_gap or count >= limit * 3)
            if cut:
                chunks.append((start, ordered[i - 1], count, title))
                start, count, title = r, 0, None
            if title is None and is_heading(r):
                title = info['first_text']
            if content:
                count += 1
        chunks.append((start, ordered[-1], count, title))
        if len(chunks) > 1 and chunks[-1][2] < limit / 3:
            a, b = chunks[-2], chunks[-1]
            chunks[-2:] = [(a[0], b[1], a[2] + b[2], a[3])]
        for a, b, count, title in chunks:
            if count == 0:
                continue
            n_formulas = sum(1 for ref, c in cells.items()
                             if c['f'] is not None and a <= xlsx.split_ref(ref)[1] <= b)
            reads = set()
            for ref, c in cells.items():
                if c['f'] is not None and a <= xlsx.split_ref(ref)[1] <= b:
                    reads.update(t for t, *_ in workbook.references(c['f'], name) if t != name and t in tabs)
            units.append({
                'id': f'{tab_meta["file"][3:]}-r{a:04d}-r{b:04d}',
                'tab': name,
                'view': f'snapshot/view/{tab_meta["file"]}.md',
                'rows': [a, b],
                'kind': 'formulas' if n_formulas else 'data',
                'formula_cells': n_formulas,
                'reads_tabs': sorted(reads),
                'starts_at': (title or '')[:80],
            })
    with open(os.path.join(args.target_dir, 'units.json'), 'w', encoding='utf-8') as fh:
        json.dump(units, fh, indent=1)
        fh.write('\n')
    for u in units:
        print(f"{u['id']:45} {u['kind']:8} formulas={u['formula_cells']:5}  {u['starts_at']}")
    print(len(units), 'units')


if __name__ == '__main__':
    main()
