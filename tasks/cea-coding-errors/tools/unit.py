"""Print everything needed to audit one unit: its rows, the tab's header rows,
the notes on those rows, and the mechanical leads that touch them.

    python3 unit.py <target-dir> <unit-id>
    python3 unit.py <target-dir> <unit-id> --cells    also list every cell in the unit, one per line
    python3 unit.py <target-dir> <unit-id> --leads    also show what other agents left on these rows:
                                                      handoffs and findings already filed
"""
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx

HEADER_ROWS = 4


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    target, unit_id = sys.argv[1].rstrip('/'), sys.argv[2]
    with open(os.path.join(target, 'units.json'), encoding='utf-8') as fh:
        units = {u['id']: u for u in json.load(fh)}
    if unit_id not in units:
        sys.exit(f'unknown unit {unit_id!r}')
    unit = units[unit_id]
    first, last = unit['rows']
    tab = unit['tab']
    print(f'# Unit {unit_id}: tab "{tab}", rows {first} to {last}, {unit["formula_cells"]} formula cells\n')

    print('## Rows (header rows first)\n')
    with open(os.path.join(target, unit['view']), encoding='utf-8') as fh:
        keep = False
        for line in fh:
            m = re.match(r'\[(\d+)\]', line)
            if m:
                row = int(m.group(1))
                keep = row <= HEADER_ROWS or first <= row <= last
            elif not line.startswith('    '):
                keep = False
            if keep:
                print(line.rstrip('\n'))

    print('\n## Notes on cells in these rows\n')
    grouped = {}
    for ref, text in workbook.load_notes(target).get(tab, {}).items():
        if first <= xlsx.split_ref(ref)[1] <= last:
            grouped.setdefault(text, []).append(ref)
    for text, refs in grouped.items():
        refs.sort(key=lambda r: tuple(reversed(xlsx.split_ref(r))))
        print(f'- **{", ".join(refs)}**: {text}')
    if not grouped:
        print('None.')

    print('\n## Mechanical leads touching these rows (a script\'s output: most are deliberate)\n')
    lead_path = os.path.join(target, 'mechanical.md')
    found = False
    if os.path.exists(lead_path):
        section, entry = '', []

        def flush():
            nonlocal found
            if not entry:
                return
            head = entry[0]
            m = re.match(r'- \*\*(.+?) row (\d+)\*\*', head) or re.match(r'- `(.+?)!([A-Z]+)(\d+)`', head)
            if m:
                row = int(m.groups()[-1])
                if m.group(1) == tab and first <= row <= last:
                    if not found or flush.section != section:
                        print(f'{section}')
                        flush.section = section
                    print('\n'.join(entry))
                    found = True
        flush.section = None
        with open(lead_path, encoding='utf-8') as fh:
            for line in fh:
                line = line.rstrip('\n')
                if line.startswith('## '):
                    flush()
                    entry, section = [], line
                elif line.startswith('- '):
                    flush()
                    entry = [line]
                elif line.startswith('  ') and entry:
                    entry.append(line)
            flush()
    if not found:
        print('None.')

    if '--leads' in sys.argv:
        print('\n## Leads other agents left for these rows (unverified claims: test them, do not trust them)\n')
        found = False
        for path in sorted(glob.glob(os.path.join(target, 'coverage', '*.json'))):
            try:
                with open(path, encoding='utf-8') as fh:
                    rec = json.load(fh)
            except (ValueError, OSError):
                continue
            for item in rec.get('handoffs') or [] if isinstance(rec, dict) else []:
                if not isinstance(item, dict):
                    continue
                try:
                    htab, href = workbook.parse_address(str(item.get('cells', '')).split(':')[0])
                    row = xlsx.split_ref(href)[1]
                except (AttributeError, ValueError, TypeError):
                    continue
                if htab == tab and first <= row <= last:
                    print(f"- `{item.get('cells')}`: {' '.join(str(item.get('note', '')).split())[:600]}")
                    found = True
        if not found:
            print('None.')

        print('\n## Findings already filed on these rows (other agents\' claims: do not file them again)\n')
        found = False
        for path in sorted(glob.glob(os.path.join(target, 'findings', '*.json'))):
            try:
                with open(path, encoding='utf-8') as fh:
                    rec = json.load(fh)
            except (ValueError, OSError):
                continue
            if not isinstance(rec, dict) or not rec.get('claim'):
                continue
            for address in rec.get('cells') or []:
                htab, _, href = str(address).rpartition('!')
                rows = [int(x) for x in re.findall(r'[0-9]+', href)]
                if htab.strip("'") == tab and rows and min(rows) <= last and max(rows) >= first:
                    print(f"- `{os.path.basename(path)[:-5]}` ({address}): {' '.join(str(rec['claim']).split())[:300]}")
                    found = True
                    break
        if not found:
            print('None.')

    else:
        print('\nOther agents\' leads and findings on these rows are hidden so that your examination is your own. '
              'When you have finished it, run this again with --leads before you file anything.')

    if '--cells' in sys.argv:
        _, tabs = workbook.load(target)
        print('\n## Every cell in the unit\n')
        cells = tabs[tab]
        for ref in sorted(cells, key=lambda r: tuple(reversed(xlsx.split_ref(r)))):
            col, row = xlsx.split_ref(ref)
            if first <= row <= last:
                c = cells[ref]
                v = f'{c["v"]:.10g}' if c['t'] == 'n' else repr(c['v'])
                print(f'{ref}\t{v}\t{"=" + c["f"] if c["f"] is not None else ""}')


if __name__ == '__main__':
    main()
