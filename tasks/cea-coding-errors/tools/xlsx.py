"""Minimal .xlsx reader using only the standard library.

Reads values, formulas (shared formulas expanded), number formats, notes and
hyperlinks. Enough to audit a workbook; not a general-purpose library.
"""
import re
import zipfile
import xml.etree.ElementTree as ET

M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
PR = '{http://schemas.openxmlformats.org/package/2006/relationships}'

BUILTIN_FORMATS = {
    0: 'General', 1: '0', 2: '0.00', 3: '#,##0', 4: '#,##0.00', 9: '0%',
    10: '0.00%', 11: '0.00E+00', 14: 'm/d/yyyy', 37: '#,##0;(#,##0)',
    38: '#,##0;[Red](#,##0)', 39: '#,##0.00;(#,##0.00)', 49: '@',
}

TOKEN = re.compile(r'''
    (?P<str>"(?:[^"]|"")*")
  | (?P<sheet>'(?:[^']|'')*'!|[A-Za-z_][\w.]*!)
  | (?P<open>\$?[A-Za-z]{1,3}\$?[0-9]+:\$?[A-Za-z]{1,3}(?![\w(.$]))
  | (?P<cell>\$?[A-Za-z]{1,3}\$?[0-9]+(?![\w(.]))
  | (?P<cols>\$?[A-Za-z]{1,3}:\$?[A-Za-z]{1,3}(?![\w(.]))
  | (?P<rows>\$?[0-9]+:\$?[0-9]+(?![\w(.:]))
  | (?P<name>[A-Za-z_][\w.]*)
  | (?P<num>[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)
  | (?P<other>.)
''', re.X | re.S)

CELL = re.compile(r'(\$?)([A-Z]{1,3})(\$?)([0-9]+)$')


def col_to_num(col):
    n = 0
    for ch in col:
        n = n * 26 + ord(ch) - 64
    return n


def num_to_col(n):
    s = ''
    while n > 0:
        n, rem = divmod(n - 1, 26)
        s = chr(65 + rem) + s
    return s


def split_ref(ref):
    m = re.match(r'([A-Z]+)([0-9]+)$', ref)
    return col_to_num(m.group(1)), int(m.group(2))


def tokens(formula):
    for m in TOKEN.finditer(formula):
        kind, text = m.lastgroup, m.group()
        yield kind, text.upper() if kind in ('cell', 'cols', 'open') else text


def split_open(kind, text):
    """An open-ended range such as B$4:B is handled as its first cell plus a column."""
    if kind != 'open':
        return [(kind, text)]
    first, col = text.split(':')
    return [('cell', first), ('other', ':'), ('cols', col)]


def shift_formula(formula, dcol, drow):
    """Translate a formula as a spreadsheet does when it is copied by (dcol, drow)."""
    out = []
    for kind, text in (piece for token in tokens(formula) for piece in split_open(*token)):
        if kind == 'cell':
            cabs, col, rabs, row = CELL.match(text).groups()
            if not cabs:
                col = num_to_col(col_to_num(col) + dcol)
            if not rabs:
                row = str(int(row) + drow)
            text = f'{cabs}{col}{rabs}{row}'
        elif kind == 'cols':
            parts = []
            for part in text.split(':'):
                if part.startswith('$'):
                    parts.append(part)
                else:
                    parts.append(num_to_col(col_to_num(part) + dcol))
            text = ':'.join(parts)
        elif kind == 'rows':
            text = ':'.join(p if p.startswith('$') else str(int(p) + drow) for p in text.split(':'))
        out.append(text)
    return ''.join(out)


def to_r1c1(formula, col, row):
    """Position-independent form: two cells hold 'the same' formula iff this matches."""
    out = []
    for kind, text in (piece for token in tokens(formula) for piece in split_open(*token)):
        if kind == 'cell':
            cabs, c, rabs, r = CELL.match(text).groups()
            cn, rn = col_to_num(c), int(r)
            rpart = f'R{rn}' if rabs else ('R' if rn == row else f'R[{rn - row}]')
            cpart = f'C{cn}' if cabs else ('C' if cn == col else f'C[{cn - col}]')
            text = rpart + cpart
        elif kind == 'cols':
            parts = []
            for part in text.split(':'):
                if part.startswith('$'):
                    parts.append(f'C{col_to_num(part[1:])}')
                else:
                    d = col_to_num(part) - col
                    parts.append('C' if d == 0 else f'C[{d}]')
            text = ':'.join(parts)
        elif kind == 'rows':
            text = ':'.join(f'R{p[1:]}' if p.startswith('$') else 'R' if int(p) == row else f'R[{int(p) - row}]'
                            for p in text.split(':'))
        out.append(text)
    return ''.join(out)


DUMMY = 'IFERROR(__xludf.DUMMYFUNCTION('


def unwrap(formula):
    """(original formula, what follows it in the wrapper), or None if not wrapped. An export puts
    Google-only functions in IFERROR(__xludf.DUMMYFUNCTION("<text>"), <stored result>) and
    breaks <text> into pieces joined by &."""
    if not formula or not formula.startswith(DUMMY):
        return None
    i, parts = len(DUMMY), []
    while i < len(formula):
        if formula[i] != '"':
            return None
        j, piece = i + 1, []
        while j < len(formula):
            if formula[j] == '"':
                if formula[j + 1:j + 2] == '"':
                    piece.append('"')
                    j += 2
                    continue
                break
            piece.append(formula[j])
            j += 1
        parts.append(''.join(piece))
        i = j + 1
        if formula[i:i + 1] == '&':
            i += 1
            continue
        break
    return ''.join(parts), formula[i:]


def google_formula(formula):
    """The original Google formula if this one is an export's wrapper around it, else None."""
    found = unwrap(formula)
    return found[0] if found else None


def logical(formula):
    """The formula to reason about: the recovered Google formula when wrapped, else as is."""
    return google_formula(formula) or formula


def _text(si):
    return ''.join(t.text or '' for t in si.iter(M + 't')
                   if not any(a.tag == M + 'rPh' for a in ())) if si is not None else ''


def _si_text(si):
    parts = []
    for child in si:
        if child.tag == M + 't':
            parts.append(child.text or '')
        elif child.tag == M + 'r':
            parts.extend(t.text or '' for t in child.findall(M + 't'))
    return ''.join(parts)


def _resolve(base, target):
    if target.startswith('/'):
        return target.lstrip('/')
    parts = base.split('/')[:-1]
    for seg in target.split('/'):
        if seg == '..':
            parts.pop()
        elif seg != '.':
            parts.append(seg)
    return '/'.join(parts)


def _rels(z, part):
    d, f = part.rsplit('/', 1)
    path = f'{d}/_rels/{f}.rels'
    if path not in z.namelist():
        return {}
    root = ET.fromstring(z.read(path))
    return {r.get('Id'): (r.get('Type').rsplit('/', 1)[-1], r.get('Target'), r.get('TargetMode'))
            for r in root.findall(PR + 'Relationship')}


def reopen(formula, rows):
    """Undo what Google's export does to an open-ended range. B$4:B is written with the row count
    of the tab that holds the formula as its last row, whichever tab the range points at."""
    wrapped = unwrap(formula)
    if wrapped:
        inner = reopen(wrapped[0], rows)
        return formula if inner == wrapped[0] else DUMMY + '"' + inner.replace('"', '""') + '"' + wrapped[1]
    return re.sub(r'(\$?\b[A-Z]{1,3}\$?[0-9]+:\$?[A-Z]{1,3})' + str(rows) + r'(?![\w(.])', r'\1', formula)


def hidden_length(cells, rows):
    """The row count of a tab whose empty last rows the export left out. A formula filled down with an
    open-ended range shows it: the start moves with the row or is anchored, and the unanchored end stays put."""
    seen = {}
    for ref, cell in cells.items():
        col, row = split_ref(ref)
        for left, fixed, start, right, end in re.findall(
                r'\b([A-Z]{1,3})(\$?)([0-9]+):\$?([A-Z]{1,3})([0-9]+)(?![\w(.])', google_formula(cell['f']) or cell['f'] or ''):
            if int(end) > max(rows, 100):
                seen.setdefault((int(end), col, left, right, fixed or int(start) - row), set()).add(row)
    ends = {}
    for (end, *_), where in seen.items():
        ends[end] = max(ends.get(end, 0), len(where))
    end = max(ends, key=ends.get, default=None)
    return end if end and ends[end] > 1 else None


def load(path):
    """Return {'sheets': [{'name', 'state', 'cells': {ref: cell}, 'notes': {ref: text}}], 'names': {named range: formula}}.

    cell = {'v': value, 't': 'n'|'s'|'b'|'e'|'blank', 'f': formula or None,
            'fmt': number format or None, 'link': url or None}
    A sheet's 'spilled' set names the cells filled by an array formula in another cell. An export gives
    such a cell its value, sometimes with a stand-in formula, which is dropped here.
    """
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        shared = [_si_text(si) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall(M + 'si')]

    styles = ET.fromstring(z.read('xl/styles.xml'))
    custom = {int(n.get('numFmtId')): n.get('formatCode')
              for n in styles.findall(f'{M}numFmts/{M}numFmt')}
    xf_fmt = []
    for xf in styles.findall(f'{M}cellXfs/{M}xf'):
        fid = int(xf.get('numFmtId') or 0)
        xf_fmt.append(custom.get(fid) or BUILTIN_FORMATS.get(fid) or f'fmt#{fid}')

    wb = ET.fromstring(z.read('xl/workbook.xml'))
    wb_rels = _rels(z, 'xl/workbook.xml')
    sheets = []
    for s in wb.find(M + 'sheets'):
        part = _resolve('xl/workbook.xml', wb_rels[s.get(R + 'id')][1])
        root = ET.fromstring(z.read(part))
        rels = _rels(z, part)
        cells, masters, spilled = {}, {}, set()
        for c in root.iter(M + 'c'):
            ref = c.get('r')
            t = c.get('t') or 'n'
            v_el, f_el = c.find(M + 'v'), c.find(M + 'f')
            raw = v_el.text if v_el is not None else None
            if t == 's' and raw is not None:
                value, kind = shared[int(raw)], 's'
            elif t == 'inlineStr':
                value, kind = _si_text(c.find(M + 'is')), 's'
            elif t == 'str':
                value, kind = raw or '', 's'
            elif t == 'b':
                value, kind = raw == '1', 'b'
            elif t == 'e':
                value, kind = raw, 'e'
            elif raw is None:
                value, kind = None, 'blank'
            else:
                value, kind = float(raw), 'n'
            formula = None
            if f_el is not None:
                if f_el.get('t') == 'shared':
                    si = f_el.get('si')
                    if f_el.text:
                        masters[si] = (ref, f_el.text)
                        formula = f_el.text
                    else:
                        mref, mtext = masters[si]
                        mc, mr = split_ref(mref)
                        cc, cr = split_ref(ref)
                        formula = shift_formula(mtext, cc - mc, cr - mr)
                else:
                    formula = f_el.text
                    if f_el.get('t') == 'array' and ':' in (f_el.get('ref') or ''):
                        (c1, r1), (c2, r2) = map(split_ref, f_el.get('ref').split(':'))
                        spilled.update(f'{num_to_col(x)}{y}' for x in range(c1, c2 + 1) for y in range(r1, r2 + 1))
                        spilled.discard(ref)
                    if google_formula(formula) == '"COMPUTED_VALUE"':
                        spilled.add(ref)
                        formula = None
            if kind == 'blank' and formula is None:
                continue
            fmt = xf_fmt[int(c.get('s') or 0)] if xf_fmt else None
            cells[ref] = {'v': value, 't': kind, 'f': formula,
                          'fmt': None if fmt == 'General' else fmt, 'link': None}
        rows = max((int(r.get('r')) for r in root.iter(M + 'row')), default=0)
        ends = [n for n in [rows if rows > 100 else 0, hidden_length(cells, rows)] if n]
        for cell in cells.values():
            for n in ends if cell['f'] else ():
                cell['f'] = reopen(cell['f'], n)
        for h in root.iter(M + 'hyperlink'):
            rid = h.get(R + 'id')
            if rid in rels and h.get('ref') in cells:
                cells[h.get('ref')]['link'] = rels[rid][1]
        notes = {}
        for kind, target, _ in rels.values():
            if kind == 'comments':
                croot = ET.fromstring(z.read(_resolve(part, target)))
                for cm in croot.iter(M + 'comment'):
                    notes[cm.get('ref')] = ''.join(t.text or '' for t in cm.iter(M + 't')).strip()
        merges = [m.get('ref') for m in root.iter(M + 'mergeCell')]
        sheets.append({'name': s.get('name'), 'state': s.get('state') or 'visible',
                       'cells': cells, 'notes': notes, 'merges': merges,
                       'spilled': {r for r in spilled if r in cells and cells[r]['f'] is None}})
    names = {n.get('name'): n.text for n in wb.iter(M + 'definedName')
             if n.text and not n.get('name').startswith(('_xlnm', 'Z_'))}
    return {'sheets': sheets, 'names': names}
