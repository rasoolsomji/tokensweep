"""Find rows of a tab that contain all the given pieces of text, and print them whole.

    python3 lookup.py <target-dir> 'GBD estimates' 'Bauchi' 'Under 5' ['Deaths' ...]

For reading pasted data tables that are too large to read in full. Matching ignores
case. In a tab with several tables side by side, a match is reported per table block.
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    _, tabs = workbook.load(sys.argv[1].rstrip('/'))
    tab, wanted = sys.argv[2], [w.lower() for w in sys.argv[3:]]
    if tab not in tabs:
        sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
    rows = {}
    for ref, cell in tabs[tab].items():
        col, row = xlsx.split_ref(ref)
        rows.setdefault(row, {})[col] = (ref, cell)
    shown = 0
    for row in sorted(rows):
        cols = sorted(rows[row])
        blocks, current = [], [cols[0]]
        for c in cols[1:]:
            if c == current[-1] + 1:
                current.append(c)
            else:
                blocks.append(current)
                current = [c]
        blocks.append(current)
        for block in blocks:
            texts = [str(rows[row][c][1]['v']).lower() for c in block if rows[row][c][1]['t'] == 's']
            if all(any(w == t or w in t for t in texts) for w in wanted):
                parts = []
                for c in block:
                    ref, cell = rows[row][c]
                    v = f'{cell["v"]:.10g}' if cell['t'] == 'n' else str(cell['v'])
                    parts.append(f'{ref}={v[:60]}')
                print(' | '.join(parts))
                shown += 1
                if shown >= 200:
                    print('... stopping at 200 matches; add more text to narrow it')
                    return
    if not shown:
        print('no row contains all of: ' + ', '.join(sys.argv[3:]))


if __name__ == '__main__':
    main()
