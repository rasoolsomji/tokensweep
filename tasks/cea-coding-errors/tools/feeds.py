"""Maintainer tool: which cells of a supporting workbook a model copied its typed numbers from.

    python3 feeds.py <model-target-dir> <folder under sources/>

Looks at every typed number in the model whose own note, row label or row source cites
the workbook, and lists the workbook's cells that equal it once rounded the way it was typed
(or, failing that, lie within 0.1% of it).
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx
from whence import places


def feeds(model_dir, folder):
    """[(model cell, typed value, [(supporting cell, value, is formula)], cited by the cell itself)]"""
    _, tabs = workbook.load(model_dir)
    notes = workbook.load_notes(model_dir)
    _, book = workbook.load(os.path.join(model_dir, 'sources', folder))
    link = re.compile(r'spreadsheets/d/' + re.escape(folder))
    numbers = [(f'{t}!{ref}', c['v'], c['f'] is not None) for t, cells in book.items() for ref, c in cells.items() if c['t'] == 'n']
    out = []
    for tab, cells in tabs.items():
        citing = {}
        for ref, cell in cells.items():
            said = ' '.join([cell.get('link') or '', cell['f'] or '', notes.get(tab, {}).get(ref, ''),
                             cell['v'] if isinstance(cell['v'], str) else ''])
            if link.search(said):
                citing.setdefault(xlsx.split_ref(ref)[1], set()).add(ref)
        for row, who in citing.items():
            own = {r for r in who if cells[r]['t'] == 'n'}
            for ref, cell in cells.items():
                if xlsx.split_ref(ref)[1] != row or (own == who and ref not in own):
                    continue
                for value in workbook.typed_numbers(cell):
                    digits = places(value)
                    hits = [n for n in numbers if round(n[1], digits) == round(value, digits)]
                    if not hits and value:
                        hits = [n for n in numbers if abs(n[1] - value) < abs(value) / 1000]
                    hits.sort(key=lambda n: (not n[2], abs(n[1] - value)))
                    out.append((f'{tab}!{ref}', value, hits, ref in own))
    out.sort(key=lambda x: (x[0].split('!')[0], xlsx.split_ref(x[0].split('!')[1])[::-1]))
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for cell, value, hits, own in feeds(sys.argv[1].rstrip('/'), sys.argv[2]):
        shown = ', '.join(f'{c} = {v:.8g}{"" if f else " (typed)"}' for c, v, f in hits[:4]) or 'no match'
        more = f' and {len(hits) - 4} more' if len(hits) > 4 else ''
        print(f'{cell} = {value:.8g}{"  [note on the cell itself]" if own else ""}: {shown}{more}')


if __name__ == '__main__':
    main()
