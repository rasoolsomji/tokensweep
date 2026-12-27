"""Load a target's text snapshot (snapshot/cells/*.tsv) back into memory."""
import json
import os


_MERGES = {}
_KNOWN_TABS = set()


def unesc(text):
    out, i = [], 0
    while i < len(text):
        ch = text[i]
        if ch == '\\' and i + 1 < len(text):
            nxt = text[i + 1]
            out.append({'t': '\t', 'n': '\n', '\\': '\\'}.get(nxt, nxt))
            i += 2
        else:
            out.append(ch)
            i += 1
    return ''.join(out)


def load(target_dir):
    """Return (meta, {tab name: {cell ref: {'t', 'v', 'f', 'fmt', 'link'}}})."""
    snap = os.path.join(target_dir, 'snapshot')
    with open(os.path.join(snap, 'meta.json'), encoding='utf-8') as fh:
        meta = json.load(fh)
    tabs = {}
    for tab in meta['tabs']:
        cells = {}
        with open(os.path.join(snap, 'cells', tab['file'] + '.tsv'), encoding='utf-8') as fh:
            next(fh)
            for line in fh:
                ref, kind, value, fmt, formula, link = line.rstrip('\n').split('\t')
                value = unesc(value)
                if kind == 'n':
                    value = float(value)
                elif kind == 'b':
                    value = value == 'TRUE'
                elif kind == 'blank':
                    value = None
                cells[ref] = {'t': kind, 'v': value, 'f': unesc(formula)[1:] if formula else None,
                              'fmt': unesc(fmt) or None, 'link': unesc(link) or None}
        tabs[tab['name']] = cells
        _KNOWN_TABS.add(tab['name'])
    merge_path = os.path.join(snap, 'merges.json')
    if os.path.exists(merge_path):
        with open(merge_path, encoding='utf-8') as fh:
            for name, ranges in json.load(fh).items():
                if name in tabs:
                    _MERGES[id(tabs[name])] = ranges
    return meta, tabs


def is_data(cells):
    """A tab of pasted data: no formulas, or a stray one among thousands of values."""
    return sum(c['f'] is not None for c in cells.values()) * 1000 < max(len(cells), 1)


def typed_numbers(cell):
    """The numbers someone typed into a cell: its value if it has no formula, otherwise the
    constants of four or more digits inside the formula, as in =2.80633*0.9."""
    import xlsx
    if cell['f'] is None:
        return [cell['v']] if cell['t'] == 'n' else []
    if xlsx.google_formula(cell['f']) is not None:
        return []
    found = [text for kind, text in xlsx.tokens(cell['f']) if kind == 'num']
    return [float(x) for x in found if len(x.replace('.', '').strip('0')) >= 4]


def parse_address(address, default_tab=None):
    """'Main CEA!I20' -> ('Main CEA', 'I20'). Quotes around the tab name are optional.
    A tab whose real name has stray spaces at either end is still found."""
    if '!' in address:
        tab, ref = address.rsplit('!', 1)
        if len(tab.strip()) >= 2 and tab.strip()[0] == tab.strip()[-1] == "'":
            tab = tab.strip()[1:-1].replace("''", "'")
        if tab not in _KNOWN_TABS:
            alike = [name for name in _KNOWN_TABS if name.strip() == tab.strip()]
            tab = alike[0] if alike else tab.strip()
    else:
        tab, ref = default_tab, address
    return tab, ref.replace('$', '').strip().upper()


def references(formula, tab):
    """Cells and ranges a formula points at: [(tab, c1, r1, c2, r2)], rows None for whole columns.
    Whole rows are given as columns A to ZZ."""
    import xlsx
    toks = list(xlsx.tokens(xlsx.logical(formula)))
    out, sheet, i = [], None, 0
    while i < len(toks):
        kind, text = toks[i]
        if kind == 'sheet':
            sheet = text[:-1]
            if sheet.startswith("'"):
                sheet = sheet[1:-1].replace("''", "'")
        elif kind == 'cell':
            c1, r1 = xlsx.split_ref(text.replace('$', ''))
            c2, r2 = c1, r1
            if i + 2 < len(toks) and toks[i + 1][1] == ':' and toks[i + 2][0] == 'cell':
                c2, r2 = xlsx.split_ref(toks[i + 2][1].replace('$', ''))
                i += 2
            out.append((sheet or tab, min(c1, c2), min(r1, r2), max(c1, c2), max(r1, r2)))
            sheet = None
        elif kind == 'open':
            a, b = text.replace('$', '').split(':')
            out.append((sheet or tab, xlsx.split_ref(a)[0], None, xlsx.col_to_num(b), None))
            sheet = None
        elif kind == 'cols':
            a, b = text.replace('$', '').split(':')
            out.append((sheet or tab, xlsx.col_to_num(a), None, xlsx.col_to_num(b), None))
            sheet = None
        elif kind == 'rows':
            r1, r2 = sorted(int(x) for x in text.replace('$', '').split(':'))
            out.append((sheet or tab, 1, r1, 702, r2))
            sheet = None
        elif kind != 'other' or text.strip():
            sheet = None
        i += 1
    return out


def row_label(cells, col, row):
    """Descriptive text for the row, found by walking left from the given column.
    The walk stops at the first empty cell after some text has been seen, so that in
    a tab holding several tables side by side the label comes from the cell's own table."""
    import xlsx
    found, seen = [], False
    for c in range(min(col - 1, 400), 0, -1):
        cell = cells.get(f'{xlsx.num_to_col(c)}{row}')
        if cell is None:
            if seen:
                break
            continue
        if cell['t'] == 's' and isinstance(cell['v'], str) and cell['v'].strip():
            text = ' '.join(cell['v'].split())
            if len(text) > 1:
                if text not in found:
                    found.insert(0, text)
                seen = len(found) >= 3 or any(len(x) >= 12 for x in found)
    if not found:
        return ''
    longest = max(found, key=len)
    if len(longest) >= 25 or len(found) == 1:
        return longest
    return ' · '.join(found)


_HEADER_ROWS = {}


def col_header(cells, col, row, header_rows=3):
    """Text above the column in the top rows. A top row with far fewer labels than
    the fullest one is a merged group heading and is left out."""
    import xlsx
    key = id(cells)
    if key not in _HEADER_ROWS:
        counts = {}
        for ref, cell in cells.items():
            c, r = xlsx.split_ref(ref)
            if r <= header_rows and c >= 6 and cell['t'] == 's' and cell['f'] is None and str(cell['v']).strip():
                counts[r] = counts.get(r, 0) + 1
        fullest = max(counts.values(), default=0)
        _HEADER_ROWS[key] = [r for r in sorted(counts) if counts[r] * 2 >= fullest]
    parts = []
    for r in _HEADER_ROWS[key]:
        if r >= row:
            continue
        source = col
        for rng in _MERGES.get(key, ()):
            a, _, b = rng.partition(':')
            (c1, r1), (c2, r2) = xlsx.split_ref(a), xlsx.split_ref(b or a)
            if r1 <= r <= r2 and c1 <= col <= c2:
                source = c1
                break
        cell = cells.get(f'{xlsx.num_to_col(source)}{r}')
        if cell and cell['t'] == 's' and str(cell['v']).strip():
            parts.append(' '.join(str(cell['v']).split()))
    return ' / '.join(parts)


def load_notes(target_dir):
    """{tab name: {cell ref: note text}} from snapshot/notes/."""
    import re
    snap = os.path.join(target_dir, 'snapshot')
    with open(os.path.join(snap, 'meta.json'), encoding='utf-8') as fh:
        meta = json.load(fh)
    notes = {}
    for tab in meta['tabs']:
        path = os.path.join(snap, 'notes', tab['file'] + '.md')
        notes[tab['name']] = {}
        if os.path.exists(path):
            with open(path, encoding='utf-8') as fh:
                for line in fh:
                    m = re.match(r'- \*\*([A-Z]+[0-9]+)\*\*(?: \[also ([A-Z0-9 ]+)\])?: (.*)', line)
                    if m:
                        for ref in [m.group(1)] + (m.group(2) or '').split():
                            notes[tab['name']][ref] = m.group(3).strip()
    return notes
