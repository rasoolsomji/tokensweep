"""Print two ranges of the same shape side by side and mark where they differ.

    python3 compare.py <target-dir> 'Simple CEA!I11:AB11' 'Main CEA!I36:AB36'
"""
import math
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx


def cells(address):
    tab, ref = workbook.parse_address(address)
    a, b = ref.split(':') if ':' in ref else (ref, ref)
    (c1, r1), (c2, r2) = xlsx.split_ref(a), xlsx.split_ref(b)
    return tab, [f'{xlsx.num_to_col(c)}{r}' for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)]


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    _, tabs = workbook.load(sys.argv[1])
    (ta, la), (tb, lb) = cells(sys.argv[2]), cells(sys.argv[3])
    for t in (ta, tb):
        if t not in tabs:
            sys.exit(f'unknown tab {t!r}')
    if len(la) != len(lb):
        sys.exit(f'ranges differ in size: {len(la)} and {len(lb)} cells')
    differ = 0
    for ra, rb in zip(la, lb):
        va = (tabs[ta].get(ra) or {}).get('v')
        vb = (tabs[tb].get(rb) or {}).get('v')
        if isinstance(va, float) and isinstance(vb, float):
            same = math.isclose(va, vb, rel_tol=1e-9, abs_tol=1e-12)
        else:
            same = va == vb
        differ += not same
        show = lambda v: f'{v:.10g}' if isinstance(v, float) else repr(v)
        print(f'{"  " if same else "* "}{ta}!{ra} = {show(va)}    {tb}!{rb} = {show(vb)}')
    print(f'{len(la)} pairs compared, {differ} differ')


if __name__ == '__main__':
    main()
