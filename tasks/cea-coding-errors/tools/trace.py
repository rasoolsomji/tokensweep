"""Show what a cell is, what it reads from and what reads from it.

    python3 trace.py <target-dir> 'Main CEA!I20' ['Inputs!H45' 'Main CEA!I30:K30' ...]

    python3 trace.py <target-dir> --brief 'Main CEA!I190:AB190'
        One line per cell and per cell it reads, flagging a reference that lands
        in a column with a different header. For checking a whole row quickly.

Readers that reach a cell only through a range of more than 400 cells (a whole-table
lookup) are not listed.
"""
import os
import re
import sys

sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx
from snapshot import col_ranges


def describe(tabs, tab, ref):
    cells = tabs.get(tab, {})
    cell = cells.get(ref)
    col, row = xlsx.split_ref(ref)
    label = workbook.row_label(cells, col, row)
    head = workbook.col_header(cells, col, row)
    if not label:
        for r in range(row - 1, max(0, row - 80), -1):
            above = cells.get(f'{xlsx.num_to_col(col)}{r}')
            if above and above['t'] == 's' and above['f'] is None and len(str(above['v']).strip()) > 1:
                label = f'(no row label; heading above in this column, row {r}: {" ".join(str(above["v"]).split())})'
                break
    if cell is None:
        body = '(empty)'
    else:
        v = cell['v']
        body = f'{v:.10g}' if cell['t'] == 'n' else repr(v)
        if cell['fmt']:
            body += f'  [fmt {cell["fmt"]}]'
        if cell['f'] is not None:
            body += f'  [formula ={" ".join(xlsx.logical(cell["f"]).split())[:80]}]'
        elif cell['t'] == 'n':
            body += '  [typed]'
    where = f'row: "{label[:140]}"' + (f' | column: "{head[:80]}"' if head else '')
    return body, where


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    meta, tabs = workbook.load(sys.argv[1])
    notes = workbook.load_notes(sys.argv[1])

    def note_line(t, r, indent):
        cols = [r] + [f'{xlsx.num_to_col(c)}{xlsx.split_ref(r)[1]}' for c in range(1, xlsx.split_ref(r)[0])]
        for ref in cols:
            text = notes.get(t, {}).get(ref)
            if text:
                target_cell = tabs.get(t, {}).get(ref)
                if ref != r and not (target_cell and target_cell['t'] == 's' and target_cell['f'] is None):
                    continue
                where = 'note' if ref == r else f'note on row label {ref}'
                print(f'{indent}{where}: {text[:1500]}' + (' … (cut; full text in the notes file)' if len(text) > 1500 else ''))
    dependents = {}
    for tab, cells in tabs.items():
        for ref, cell in cells.items():
            if cell['f'] is None:
                continue
            for t, c1, r1, c2, r2 in workbook.references(cell['f'], tab):
                if r1 is None:
                    continue
                if (c2 - c1 + 1) * (r2 - r1 + 1) > 400:
                    continue
                for r in range(r1, r2 + 1):
                    for c in range(c1, c2 + 1):
                        dependents.setdefault((t, f'{xlsx.num_to_col(c)}{r}'), set()).add((tab, ref))
    brief = '--brief' in sys.argv
    addresses = []
    for address in [a for a in sys.argv[2:] if a != '--brief']:
        tab, ref = workbook.parse_address(address)
        if ':' in ref:
            a, b = ref.split(':')
            (c1, r1), (c2, r2) = xlsx.split_ref(a), xlsx.split_ref(b)
            cells = [(tab, f'{xlsx.num_to_col(c)}{r}') for r in range(min(r1, r2), max(r1, r2) + 1)
                     for c in range(min(c1, c2), max(c1, c2) + 1)]
            limit = 400 if brief else 60
            if len(cells) > limit:
                print(f'{address}: {len(cells)} cells; showing the first {limit}')
            addresses += cells[:limit]
        else:
            addresses.append((tab, ref))
    if brief:
        blocks = []
        for tab, ref in addresses:
            cell = tabs.get(tab, {}).get(ref)
            col, row = xlsx.split_ref(ref)
            if cell is None or cell['f'] is None:
                blocks.append((tab, row, None, col, f'{tab}!{ref}  ' + ('(empty)' if cell is None else f'entered {cell["v"]!r}'), [], []))
                continue
            formula = xlsx.logical(cell['f'])
            head = workbook.col_header(tabs[tab], col, row)
            lines, flags = [], []
            for t, c1, r1, c2, r2 in dict.fromkeys(workbook.references(cell['f'], tab)):
                if r1 is None or t not in tabs:
                    continue
                a = f'{xlsx.num_to_col(c1)}{r1}'
                single = (c1, r1) == (c2, r2)
                target_cell = tabs[t].get(a) if single else None
                if single and target_cell and target_cell['t'] == 's' and target_cell['f'] is None:
                    lines.append(f'row {r1} of {t}: holds the text "{str(target_cell["v"])[:100]}"')
                    continue
                kind = ''
                if single and target_cell is not None:
                    kind = ' [formula]' if target_cell['f'] is not None else ' [typed]' if target_cell['t'] == 'n' else ''
                span = f'row {r1}' if single else f'{a}:{xlsx.num_to_col(c2)}{r2}'
                lines.append(f'{t} {span}: "{workbook.row_label(tabs[t], c1, r1)[:150]}"{kind}')
                other = workbook.col_header(tabs[t], c1, r1)
                anchored = re.search(r'\$' + xlsx.num_to_col(c1) + r'\$?' + str(r1) + r'(?![0-9])', formula.upper())
                if single and r1 > 4 and not anchored and head and other and other != head:
                    flags.append(f'{tab}!{ref} [{head}] reads {t}!{a}, whose column is "{other}"')
            blocks.append((tab, row, xlsx.to_r1c1(formula, col, row), col, f'={" ".join(formula.split())}', lines, flags))
        i = 0
        while i < len(blocks):
            j = i
            while (j + 1 < len(blocks) and blocks[i][2] is not None and blocks[j + 1][:3] == blocks[i][:3]
                   and blocks[j + 1][5] == blocks[i][5]):
                j += 1
            tab, row, pattern, col, text, lines, _ = blocks[i]
            if pattern is None:
                print(text)
            else:
                cols = col_ranges(b[3] for b in blocks[i:j + 1])
                print(f'{tab} row {row}, columns {cols} ({j - i + 1} cell(s), one pattern; shown as in {xlsx.num_to_col(col)}{row}): {text}')
                for line in lines:
                    print(f'      {line}')
                flags = [f for b in blocks[i:j + 1] for f in b[6]]
                for f in flags:
                    print(f'      <-- {f}')
                if not flags and j > i:
                    print('      every cell reads its own column (or a $-fixed one)')
            i = j + 1
        return
    for tab, ref in addresses:
        if tab not in tabs:
            print(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
            continue
        cell = tabs[tab].get(ref)
        body, where = describe(tabs, tab, ref)
        print(f'{tab}!{ref} = {body}')
        print(f'  {where}')
        note_line(tab, ref, '  ')
        if cell and cell['f'] is not None:
            if xlsx.google_formula(cell['f']) is not None:
                print(f'  formula (Google-only, recovered from the export wrapper): '
                      f'={" ".join(xlsx.google_formula(cell["f"]).split())}')
            else:
                print(f'  formula: ={cell["f"]}')
            print('  reads from:')
            for t, c1, r1, c2, r2 in dict.fromkeys(workbook.references(cell['f'], tab)):
                if r1 is None:
                    print(f'    {t}!{xlsx.num_to_col(c1)}:{xlsx.num_to_col(c2)} (whole columns)')
                    continue
                a = f'{xlsx.num_to_col(c1)}{r1}'
                if (c1, r1) == (c2, r2):
                    b, w = describe(tabs, t, a)
                    print(f'    {t}!{a} = {b}\n        {w}')
                    note_line(t, a, '        ')
                else:
                    z = f'{xlsx.num_to_col(c2)}{r2}'
                    _, w1 = describe(tabs, t, a)
                    _, w2 = describe(tabs, t, z)
                    print(f'    {t}!{a}:{z} (range)\n        first {w1}\n        last  {w2}')
        elif cell is not None:
            print('  entered value (no formula)')
        deps = sorted(dependents.get((tab, ref), ()))
        groups = {}
        for t, r in deps:
            c, rw = xlsx.split_ref(r)
            groups.setdefault((t, rw), []).append(c)
        print(f'  read by {len(deps)} cell(s) in {len(groups)} row(s)' + (':' if deps else ''))
        ordered = sorted(groups, key=lambda k: (k[0] == tab, k[0], k[1]))
        for t, rw in ordered[:40]:
            cols = sorted(groups[(t, rw)])
            first = f'{xlsx.num_to_col(cols[0])}{rw}'
            print(f'    {t}!{col_ranges(cols)} row {rw}  ={" ".join(xlsx.logical(tabs[t][first]["f"]).split())[:90]}   '
                  f'row: "{workbook.row_label(tabs[t], cols[0], rw)[:170]}"')
        if len(ordered) > 40:
            print(f'    ... and {len(ordered) - 40} more rows')
        print()


if __name__ == '__main__':
    main()
