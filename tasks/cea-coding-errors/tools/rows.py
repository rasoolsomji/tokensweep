"""Print chosen rows of any tab in the reading-view form, with the tab's header rows.

    python3 rows.py <target-dir> '<tab>' <first-row> <last-row> [--no-values]

For looking at rows outside your unit, or in a source workbook
(<target-dir>/sources/<folder>). --no-values leaves out the per-column values.
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx
from snapshot import view_lines


def main():
    args = [a for a in sys.argv[1:] if a != '--no-values']
    if len(args) != 4:
        sys.exit(__doc__)
    target, tab, first, last = args[0].rstrip('/'), args[1], int(args[2]), int(args[3])
    _, tabs = workbook.load(target)
    if tab not in tabs:
        sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
    notes = workbook.load_notes(target).get(tab, {})
    keep = False
    for line in view_lines({'cells': tabs[tab], 'notes': notes}):
        if line.startswith('['):
            row = int(line[1:line.index(']')])
            keep = row <= 4 or first <= row <= last
        if keep and not ('--no-values' in sys.argv and line.lstrip().startswith(('values:', ))):
            print(line if len(line) <= 3000 else line[:3000] + ' … (line cut; use --no-values or the cells file)')
    shown = {ref: text for ref, text in notes.items() if first <= xlsx.split_ref(ref)[1] <= last}
    if shown:
        print('\nNotes on these rows:')
        for ref in sorted(shown, key=lambda r: tuple(reversed(xlsx.split_ref(r)))):
            print(f'- {ref}: {shown[ref]}')


if __name__ == '__main__':
    main()
