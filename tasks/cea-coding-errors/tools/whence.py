"""Find where a typed number came from: search the target's source workbooks for
cells whose value rounds to it.

    python3 whence.py <target-dir> 'Inputs!Q30:Y30' ['Inputs!Z39' ...]

For each entered number in the given cells (including one typed inside a formula, as
in =2.80633*0.9), lists source cells (and cells in the
target's own data tabs) that equal it once rounded to the precision it was typed
at. A typed value that matches the workbook its row cites was copied, not mistyped.
Small whole numbers match too many cells to be informative and are skipped.
"""
import bisect
import glob
import os
import sys
from decimal import Decimal

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx


def places(value):
    d = Decimal(f'{value:.10g}').normalize()
    return max(0, -d.as_tuple().exponent)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    target = sys.argv[1].rstrip('/')
    _, tabs = workbook.load(target)
    wanted = []
    for address in sys.argv[2:]:
        tab, ref = workbook.parse_address(address)
        if tab not in tabs:
            sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
        a, b = ref.split(':') if ':' in ref else (ref, ref)
        (c1, r1), (c2, r2) = xlsx.split_ref(a), xlsx.split_ref(b)
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                cell = tabs[tab].get(f'{xlsx.num_to_col(c)}{r}')
                for value in workbook.typed_numbers(cell) if cell else []:
                    wanted.append((tab, f'{xlsx.num_to_col(c)}{r}', value))
    if not wanted:
        sys.exit('no entered numbers in the cells given')

    pools = [('(this workbook)', {t: c for t, c in tabs.items() if workbook.is_data(c)})]
    for meta_path in sorted(glob.glob(os.path.join(target, 'sources', '*', 'snapshot', 'meta.json'))):
        folder = os.path.dirname(os.path.dirname(meta_path))
        pools.append((os.path.basename(folder), workbook.load(folder)[1]))

    index = {}
    for name, pool in pools:
        for tab, cells in pool.items():
            for ref, cell in cells.items():
                if cell['t'] == 'n':
                    index.setdefault(round(cell['v']), []).append((name, tab, ref, cell['v'], cells))

    ordered = sorted((x for group in index.values() for x in group), key=lambda x: x[3])
    keys = [x[3] for x in ordered]

    for tab, ref, value in wanted:
        n = places(value)
        if n == 0 and abs(value) < 20:
            print(f'{tab}!{ref} = {value:.10g}: too small a whole number to search for\n')
            continue
        hits = []
        for scale, tag in ((1, ''), (100, '  (source is this value x100)'), (0.01, '  (source is this value /100)')):
            goal = value * scale
            digits = max(0, n - (2 if scale == 100 else -2 if scale == 0.01 else 0))
            for key in {round(goal) - 1, round(goal), round(goal) + 1}:
                for name, stab, sref, sval, cells in index.get(key, ()):
                    if round(sval, digits) == round(goal, digits) and (scale == 1 or places(sval) <= digits + 4):
                        exact = abs(sval - goal) < 1e-9 * max(1, abs(goal))
                        hits.append((scale != 1, not exact, name, stab, sref, sval, tag, cells))
        hits.sort(key=lambda h: h[:5])
        print(f'{tab}!{ref} = {value:.10g}: {len(hits)} matching cell(s)')
        if not any(not h[0] for h in hits) and value != 0:
            lo, hi = sorted((value * 0.999, value * 1.001))
            near = [x for x in ordered[bisect.bisect_left(keys, lo):bisect.bisect_right(keys, hi)]]
            near.sort(key=lambda x: abs(x[3] - value))
            for name, stab, sref, sval, cells in near[:5]:
                col, row = xlsx.split_ref(sref)
                print(f'    near ({100 * (sval - value) / abs(value):+.3g}%): {name} | {stab}!{sref} = {sval:.10g}   '
                      f'row: "{workbook.row_label(cells, col, row)[:100]}"')
            if near:
                print('    (a source within 0.1% was most likely revised slightly after the value was copied: not reportable)')
            else:
                print('    (nothing within 0.1% either: the value may be a judgement, or its source may have been rebuilt '
                      'or left out of sources/. Read the note before concluding anything.)')
        for _, _, name, stab, sref, sval, tag, cells in hits[:12]:
            col, row = xlsx.split_ref(sref)
            label = workbook.row_label(cells, col, row)[:110]
            print(f'    {name} | {stab}!{sref} = {sval:.10g}{tag}   row: "{label}"')
        if len(hits) > 12:
            print(f'    ... and {len(hits) - 12} more')
        print()


if __name__ == '__main__':
    main()
