"""Recalculate a snapshot, and test what a proposed correction would change.

    python3 recalc.py <target-dir>
        Recompute every formula from the entered values and report cells whose
        result differs from the value the spreadsheet had stored.

    python3 recalc.py <target-dir> --set 'Main CEA!I20==I$16*I13' --watch 'Main CEA!I193:AB193'
        Apply overrides (a formula starting with '=', or a plain value), recompute,
        and print before/after for the watched cells. --set and --watch can each be
        repeated or given several values. --set on a range ('Main CEA!I20:AB20==I$16*I13')
        takes the formula for the first cell and fills it across. Use single quotes: inside double quotes the
        shell eats the $ signs.

Only the functions listed in FUNCTIONS are supported. A formula that uses anything
else keeps its stored value, and that is reported.
"""
import argparse
import datetime
import math
import os
import re
import sys

sys.dont_write_bytecode = True
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workbook
import xlsx


class XlError(Exception):
    pass


class Unsupported(Exception):
    pass


TOK = re.compile(r'''
    \s+
  | (?P<str>"(?:[^"]|"")*")
  | (?P<sheet>'(?:[^']|'')*'!|[A-Za-z_][\w.]*!)
  | (?P<err>\#(?:REF!|N/A|VALUE!|DIV/0!|NUM!|NAME\?))
  | (?P<open>\$?[A-Za-z]{1,3}\$?[0-9]+:\$?[A-Za-z]{1,3}(?![\w(.$]))
  | (?P<cell>\$?[A-Za-z]{1,3}\$?[0-9]+(?![\w(.]))
  | (?P<cols>\$?[A-Za-z]{1,3}:\$?[A-Za-z]{1,3}(?![\w(.]))
  | (?P<rows>\$?[0-9]+:\$?[0-9]+(?![\w(.]))
  | (?P<name>[A-Za-z_][\w.]*)
  | (?P<num>[0-9]+(?:\.[0-9]*)?(?:[eE][+-]?[0-9]+)?|\.[0-9]+(?:[eE][+-]?[0-9]+)?)
  | (?P<op><=|>=|<>|[-+*/^&=<>%(),:;{}])
''', re.X)


def lex(formula):
    pos, out = 0, []
    while pos < len(formula):
        m = TOK.match(formula, pos)
        if not m:
            raise Unsupported(f'cannot read {formula[pos:pos + 20]!r}')
        if m.lastgroup:
            out.append((m.lastgroup, m.group()))
        pos = m.end()
    out.append(('end', ''))
    return out


class Range:
    def __init__(self, tab, c1, r1, c2, r2):
        self.tab, self.c1, self.r1, self.c2, self.r2 = tab, min(c1, c2), min(r1, r2), max(c1, c2), max(r1, r2)


def num(v):
    if v is None or v == '':
        return 0.0
    if isinstance(v, bool):
        return 1.0 if v else 0.0
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(v)
    except (TypeError, ValueError):
        raise XlError('#VALUE!')


LONG = 2000  # cells; ranges and arrays at least this long are worth keeping between formulas
ERRORS = {'#REF!', '#N/A', '#VALUE!', '#DIV/0!', '#NUM!', '#NAME?', '#ERROR!'}


def stored(cell):
    """A cell's value as the export has it. An error behind a Google-only formula is exported as text."""
    if not cell:
        return None
    if cell['t'] == 'e' or (cell['f'] is not None and cell['v'] in ERRORS):
        return XlError(str(cell['v']))
    return cell['v']


class Model:
    def __init__(self, tabs, omitted=(), names=None):
        self.tabs = tabs
        self.names = {n.upper(): Parser(lex(ref)).parse() for n, ref in (names or {}).items()}
        self.omitted = set(omitted)
        self.overrides = {}
        self.memo = {}
        self.ranges = {}
        self.arrays = {}
        self.at = []
        self.data_tabs = {t for t, cells in tabs.items() if workbook.is_data(cells)}
        self.unsupported = {}
        self.parsed = {}
        self.max_row = {t: max((xlsx.split_ref(r)[1] for r in c), default=1) for t, c in tabs.items()}
        self.max_col = {t: max((xlsx.split_ref(r)[0] for r in c), default=1) for t, c in tabs.items()}

    def set(self, tab, ref, content):
        self.overrides[(tab, ref)] = content
        self.memo.clear()
        self.ranges.clear()
        self.arrays.clear()
        self.data_tabs.discard(tab)

    def value(self, tab, ref):
        key = (tab, ref)
        if key in self.memo:
            v = self.memo[key]
            if isinstance(v, XlError):
                raise v
            return v
        cell = self.tabs.get(tab, {}).get(ref)
        if key in self.overrides:
            content = self.overrides[key]
            formula = content[1:] if isinstance(content, str) and content.startswith('=') else None
            const = None if formula else content
        else:
            formula = cell['f'] if cell else None
            const = stored(cell)
        if formula is None:
            v = const
        else:
            self.memo[key] = XlError('#CYCLE!')
            self.at.append(ref)
            try:
                formula = xlsx.logical(formula)
                v = self.evaluate(formula, tab)
                if self.parsed[formula][0] == 'ref' and isinstance(v, Range):
                    v = self.intersect(v, ref)
                v = self.scalar(v, tab, ref)
            except XlError as e:
                v = e
            except Unsupported as e:
                self.unsupported[key] = str(e)
                v = stored(cell)
            finally:
                self.at.pop()
        self.memo[key] = v
        if isinstance(v, XlError):
            raise v
        return v

    def scalar(self, v, tab=None, ref=None):
        if isinstance(v, Range):
            if v.c1 == v.c2 and v.r1 == v.r2:
                return self.value(v.tab, f'{xlsx.num_to_col(v.c1)}{v.r1}')
            raise Unsupported('range used as a single value')
        if isinstance(v, list):
            if not v:
                raise XlError('#N/A')
            return v[0]
        return v

    def intersect(self, rng, ref):
        """A formula that is only a reference to part of a row or column shows the cell in its own
        column or row (implicit intersection), as Excel and Google Sheets do."""
        col, row = xlsx.split_ref(ref)
        if rng.r1 == rng.r2 and rng.c1 <= col <= rng.c2:
            return Range(rng.tab, col, rng.r1, col, rng.r1)
        if rng.c1 == rng.c2 and rng.r1 <= row <= rng.r2:
            return Range(rng.tab, rng.c1, row, rng.c1, row)
        return rng

    def operand(self, v):
        """A multi-cell range or an array stays a list; anything else becomes one value."""
        if isinstance(v, Range) and not (v.c1 == v.c2 and v.r1 == v.r2):
            return self.listed(v)
        if isinstance(v, list):
            return v
        return self.scalar(v)

    def listed(self, rng):
        """The cells of a range. Long ranges and those in tabs of pasted data are kept, because formulas look
        them up over and over. One with an error in it is not: it may be a cell still being worked out."""
        key = (rng.tab, rng.c1, rng.r1, rng.c2, rng.r2)
        if key in self.ranges:
            return self.ranges[key]
        out = list(self.cells_or_errors(rng))
        if rng.tab in self.data_tabs or (len(out) >= LONG and not any(isinstance(x, XlError) for x in out)):
            self.ranges[key] = out
        return out

    def cells_or_errors(self, rng):
        for r in range(rng.r1, rng.r2 + 1):
            for c in range(rng.c1, rng.c2 + 1):
                try:
                    yield self.value(rng.tab, f'{xlsx.num_to_col(c)}{r}')
                except XlError as e:
                    yield e

    def cells(self, rng):
        for r in range(rng.r1, rng.r2 + 1):
            for c in range(rng.c1, rng.c2 + 1):
                yield self.value(rng.tab, f'{xlsx.num_to_col(c)}{r}')

    def evaluate(self, formula, tab):
        if formula not in self.parsed:
            self.parsed[formula] = Parser(lex(formula)).parse()
        return self.run(self.parsed[formula], tab)

    def run(self, node, tab):
        if node[0] == 'named':
            if node[1].upper() not in self.names:
                raise Unsupported(f'name {node[1]}')
            node = self.names[node[1].upper()]
        kind = node[0]
        if kind == 'lit':
            return node[1]
        if kind == 'err':
            raise XlError(node[1])
        if kind == 'ref':
            _, sheet, c1, r1, c2, r2 = node
            sheet = sheet or tab
            if sheet in self.omitted:
                raise Unsupported('reads a tab left out of this snapshot')
            if sheet not in self.tabs:
                raise XlError('#REF!')
            if r1 is None:
                r1, r2 = 1, self.max_row[sheet]
            elif r2 is None:
                r2 = max(r1, self.max_row[sheet])
            if c1 is None:
                c1, c2 = 1, self.max_col[sheet]
            return Range(sheet, c1, r1, c2, r2)
        if kind == 'neg':
            return -num(self.scalar(self.run(node[1], tab)))
        if kind == 'pct':
            return num(self.scalar(self.run(node[1], tab))) / 100
        if kind == 'bin':
            if (tab, node) in self.arrays:
                return self.arrays[(tab, node)]
            op = node[1]
            a = self.operand(self.run(node[2], tab))
            b = self.operand(self.run(node[3], tab))
            if isinstance(a, list) or isinstance(b, list):
                n = len(a) if isinstance(a, list) else len(b)
                if isinstance(a, list) and isinstance(b, list) and len(a) != len(b):
                    raise Unsupported('arrays of different sizes')
                out = []
                for i in range(n):
                    x = a[i] if isinstance(a, list) else a
                    y = b[i] if isinstance(b, list) else b
                    try:
                        if isinstance(x, XlError):
                            raise x
                        if isinstance(y, XlError):
                            raise y
                        out.append(self.apply(op, x, y))
                    except XlError as e:
                        out.append(e)
                own_place = re.search(r"'(ROW|COLUMN)', \(\)", repr(node), re.I)  # differs from cell to cell
                if n >= LONG and not own_place and not any(isinstance(x, XlError) for x in out):
                    self.arrays[(tab, node)] = out
                return out
            return self.apply(op, a, b)
        if kind == 'array':
            items = [self.operand(self.run(item, tab)) for item in node[1]]
            if len(items) == 1:
                return items[0] if isinstance(items[0], list) else items
            if any(isinstance(item, list) for item in items):
                return self.joined(node[1], node[2], tab)
            return items
        if kind == 'call':
            name = node[1].upper().removeprefix('_XLFN.')
            if name not in FUNCTIONS:
                raise Unsupported(f'function {node[1]}')
            return FUNCTIONS[name](self, tab, node[2])
        raise Unsupported(str(kind))

    def joined(self, nodes, seps, tab):
        """{A1:C1,E1} side by side, or {A1:A3;A5} one above the other, as one flat list."""
        if len(seps) != 1:
            raise Unsupported('array built from several ranges')
        out = []
        for item in nodes:
            v = self.run(item, tab)
            if isinstance(v, Range):
                if (v.r1 != v.r2) if ',' in seps else (v.c1 != v.c2):
                    raise Unsupported('array built from several ranges')
                out.extend(self.cells_or_errors(v))
            elif isinstance(v, list):
                raise Unsupported('array built from several ranges')
            else:
                out.append(self.scalar(v))
        return out

    def apply(self, op, a, b):
        if True:
            if op == '&':
                return text(a) + text(b)
            if op in ('=', '<>', '<', '>', '<=', '>='):
                return compare(op, a, b)
            a, b = num(a), num(b)
            if op == '+':
                return a + b
            if op == '-':
                return a - b
            if op == '*':
                return a * b
            if op == '/':
                if b == 0:
                    raise XlError('#DIV/0!')
                return a / b
            if op == '^':
                try:
                    return a ** b
                except (OverflowError, ZeroDivisionError, ValueError):
                    raise XlError('#NUM!')
        raise Unsupported(f'operator {op}')


def text(v):
    if v is None:
        return ''
    if isinstance(v, bool):
        return 'TRUE' if v else 'FALSE'
    if isinstance(v, float):
        return f'{v:.15g}'
    return str(v)


def compare(op, a, b):
    if a is None:
        a = '' if isinstance(b, str) else 0.0
    if b is None:
        b = '' if isinstance(a, str) else 0.0

    def rank(x):
        return 2 if isinstance(x, bool) else 1 if isinstance(x, str) else 0
    if rank(a) == rank(b) == 0 and math.isclose(a, b, rel_tol=1e-15):
        a = b  # spreadsheets compare 15 significant digits, so that =0.1+0.2=0.3 is TRUE
    if rank(a) != rank(b):
        ka, kb = rank(a), rank(b)
    else:
        ka = a.lower() if isinstance(a, str) else a
        kb = b.lower() if isinstance(b, str) else b
    return {'=': ka == kb, '<>': ka != kb, '<': ka < kb, '>': ka > kb,
            '<=': ka <= kb, '>=': ka >= kb}[op]


class Parser:
    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self):
        return self.toks[self.i]

    def take(self, value=None):
        kind, text_ = self.toks[self.i]
        if value is not None and text_ != value:
            raise Unsupported(f'expected {value!r}, found {text_!r}')
        self.i += 1
        return kind, text_

    def parse(self):
        node = self.comparison()
        if self.peek()[0] != 'end':
            raise Unsupported(f'unexpected {self.peek()[1]!r}')
        return node

    def binary(self, sub, ops):
        node = sub()
        while self.peek()[0] == 'op' and self.peek()[1] in ops:
            op = self.take()[1]
            node = ('bin', op, node, sub())
        return node

    def comparison(self):
        return self.binary(self.concat, ('=', '<>', '<', '>', '<=', '>='))

    def concat(self):
        return self.binary(self.additive, ('&',))

    def additive(self):
        return self.binary(self.term, ('+', '-'))

    def term(self):
        return self.binary(self.unary, ('*', '/'))

    def unary(self):
        kind, t = self.peek()
        if kind == 'op' and t == '-':
            self.take()
            return ('neg', self.unary())
        if kind == 'op' and t == '+':
            self.take()
            return self.unary()
        return self.power()

    def power(self):
        node = self.postfix()
        if self.peek() == ('op', '^'):
            self.take()
            return ('bin', '^', node, self.unary())
        return node

    def postfix(self):
        node = self.primary()
        while self.peek() == ('op', '%'):
            self.take()
            node = ('pct', node)
        return node

    def primary(self):
        kind, t = self.take()
        if kind == 'num':
            return ('lit', float(t))
        if kind == 'str':
            return ('lit', t[1:-1].replace('""', '"'))
        if kind == 'err':
            return ('err', t)
        if kind == 'op' and t == '(':
            node = self.comparison()
            self.take(')')
            return node
        if kind == 'op' and t == '{':
            items, seps = [self.comparison()], set()
            while self.peek()[1] in (',', ';'):
                seps.add(self.take()[1])
                items.append(self.comparison())
            self.take('}')
            return ('array', tuple(items), frozenset(seps))
        sheet = None
        if kind == 'sheet':
            sheet = t[:-1]
            if sheet.startswith("'"):
                sheet = sheet[1:-1].replace("''", "'")
            kind, t = self.take()
        if kind == 'cell':
            c1, r1 = xlsx.split_ref(t.replace('$', '').upper())
            c2, r2 = c1, r1
            if self.peek() == ('op', ':') and self.toks[self.i + 1][0] == 'cell':
                self.take()
                c2, r2 = xlsx.split_ref(self.take()[1].replace('$', '').upper())
            return ('ref', sheet, c1, r1, c2, r2)
        if kind == 'open':
            a, b = t.replace('$', '').upper().split(':')
            c1, r1 = xlsx.split_ref(a)
            return ('ref', sheet, c1, r1, xlsx.col_to_num(b), None)
        if kind == 'cols':
            a, b = t.replace('$', '').upper().split(':')
            return ('ref', sheet, xlsx.col_to_num(a), None, xlsx.col_to_num(b), None)
        if kind == 'rows':
            a, b = t.replace('$', '').split(':')
            return ('ref', sheet, None, int(a), None, int(b))
        if sheet is not None:
            raise Unsupported('sheet prefix without a cell reference')
        if kind == 'name':
            if self.peek() == ('op', '('):
                self.take()
                args = []
                if self.peek() != ('op', ')'):
                    while True:
                        if self.peek()[1] in (',', ')'):
                            args.append(('lit', None))
                        else:
                            args.append(self.comparison())
                        if self.peek()[1] in (',', ';'):
                            self.take()
                            continue
                        break
                self.take(')')
                return ('call', t, tuple(args))
            if t.upper() in ('TRUE', 'FALSE'):
                return ('lit', t.upper() == 'TRUE')
            return ('named', t)
        raise Unsupported(f'unexpected {t!r}')


def numbers(model, tab, args):
    """Numeric arguments the way SUM sees them: text and blanks inside ranges are skipped."""
    for a in args:
        v = model.run(a, tab)
        if isinstance(v, Range):
            for x in model.cells(v):
                if isinstance(x, (int, float)) and not isinstance(x, bool):
                    yield float(x)
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, XlError):
                    raise x
                if isinstance(x, (int, float)) and not isinstance(x, bool):
                    yield float(x)
        elif v is not None:
            yield num(v)


def fn_if(model, tab, args):
    cond = model.scalar(model.run(args[0], tab))
    if isinstance(cond, str):
        raise XlError('#VALUE!')
    if cond:
        return model.run(args[1], tab) if len(args) > 1 else True
    return model.run(args[2], tab) if len(args) > 2 else False


def fn_iferror(model, tab, args):
    try:
        v = model.run(args[0], tab)
        return model.scalar(v) if isinstance(v, Range) and v.c1 == v.c2 and v.r1 == v.r2 else v
    except XlError:
        return model.run(args[1], tab) if len(args) > 1 else ''


def fn_average(model, tab, args):
    vals = list(numbers(model, tab, args))
    if not vals:
        raise XlError('#DIV/0!')
    return sum(vals) / len(vals)


def fn_match(model, tab, args):
    needle = model.scalar(model.run(args[0], tab))
    rng = model.run(args[1], tab)
    mode = num(model.scalar(model.run(args[2], tab))) if len(args) > 2 else 1
    if isinstance(rng, Range):
        if rng.c1 != rng.c2 and rng.r1 != rng.r2:
            raise Unsupported('MATCH over a two-dimensional range')
        values = list(model.cells_or_errors(rng))
    elif isinstance(rng, list):
        values = rng
    else:
        values = [rng]

    def comparable(v):
        if v is None or isinstance(v, XlError):
            return False
        both_numbers = isinstance(v, (int, float)) and isinstance(needle, (int, float))
        return both_numbers or type(v) is type(needle)
    if mode == 0:
        for i, v in enumerate(values, 1):
            if comparable(v) and compare('=', v, needle):
                return float(i)
        raise XlError('#N/A')
    best = None
    for i, v in enumerate(values, 1):
        if comparable(v) and (compare('<=', v, needle) if mode > 0 else compare('>=', v, needle)):
            best = i
    if best is None:
        raise XlError('#N/A')
    return float(best)


def fn_filter(model, tab, args):
    data = model.operand(model.run(args[0], tab))
    if not isinstance(data, list):
        data = [data]
    keep = [True] * len(data)
    for cond in args[1:]:
        flags = model.operand(model.run(cond, tab))
        if not isinstance(flags, list) or len(flags) != len(data):
            raise Unsupported('FILTER condition of a different size from its range')
        keep = [k and f is True or (k and isinstance(f, float) and f != 0) for k, f in zip(keep, flags)]
    out = [d for d, k in zip(data, keep) if k]
    if not out:
        raise XlError('#N/A')
    if isinstance(out[0], XlError):
        raise out[0]
    return out


def fn_sumproduct(model, tab, args):
    arrays = []
    for a in args:
        v = model.operand(model.run(a, tab))
        arrays.append(v if isinstance(v, list) else [v])
    if len({len(a) for a in arrays}) != 1:
        raise XlError('#VALUE!')
    total = 0.0
    for row in zip(*arrays):
        product = 1.0
        for x in row:
            if isinstance(x, XlError):
                raise x
            product *= float(x) if isinstance(x, (int, float)) else 0.0
        total += product
    return total


def fn_ifna(model, tab, args):
    try:
        return model.run(args[0], tab)
    except XlError as e:
        if str(e) == '#N/A':
            return model.run(args[1], tab) if len(args) > 1 else ''
        raise


def fn_index(model, tab, args):
    rng = model.run(args[0], tab)
    if isinstance(rng, list) and len(args) == 2:
        at = int(num(one(model, tab, args, 1)))
        if not 1 <= at <= len(rng):
            raise XlError('#REF!')
        if isinstance(rng[at - 1], XlError):
            raise rng[at - 1]
        return rng[at - 1]
    if not isinstance(rng, Range):
        raise Unsupported('INDEX over a non-range')
    row = int(num(model.scalar(model.run(args[1], tab)))) if len(args) > 1 and args[1] != ('lit', None) else 0
    col = int(num(model.scalar(model.run(args[2], tab)))) if len(args) > 2 and args[2] != ('lit', None) else 0
    height, width = rng.r2 - rng.r1 + 1, rng.c2 - rng.c1 + 1
    if len(args) == 2 and height == 1:
        row, col = 1, row
    if row == 0 and height == 1:
        row = 1
    if col == 0 and width == 1:
        col = 1
    if row < 1 or col < 1:
        raise Unsupported('INDEX returning a whole row or column')
    if row > height or col > width:
        raise XlError('#REF!')
    return model.value(rng.tab, f'{xlsx.num_to_col(rng.c1 + col - 1)}{rng.r1 + row - 1}')


def fn_pv(model, tab, args):
    vals = [num(model.scalar(model.run(a, tab))) for a in args]
    rate, nper, pmt = vals[0], vals[1], vals[2]
    fv = vals[3] if len(vals) > 3 else 0.0
    due = 1.0 if len(vals) > 4 and vals[4] else 0.0
    if rate == 0:
        return -(fv + pmt * nper)
    growth = (1 + rate) ** nper
    return -(fv + pmt * (1 + rate * due) * (growth - 1) / rate) / growth


def fn_fv(model, tab, args):
    rate, nper, pmt, pv, due = (num(one(model, tab, args, i, 0.0)) for i in range(5))
    due = 1.0 if due else 0.0
    if rate == 0:
        return -(pv + pmt * nper)
    growth = (1 + rate) ** nper
    return -(pv * growth + pmt * (1 + rate * due) * (growth - 1) / rate)


def fn_npv(model, tab, args):
    rate = num(one(model, tab, args, 0))
    return sum(v / (1 + rate) ** i for i, v in enumerate(numbers(model, tab, args[1:]), 1))


def one(model, tab, args, i, default=None):
    """Argument i as a single value."""
    return model.scalar(model.run(args[i], tab)) if len(args) > i and args[i] != ('lit', None) else default


def many(model, tab, node):
    """An argument as a list of values, errors left in place."""
    v = model.run(node, tab)
    if isinstance(v, Range):
        return list(model.cells_or_errors(v))
    return v if isinstance(v, list) else [v]


def criterion(want):
    """The test a SUMIF or COUNTIF criterion stands for."""
    op, goal = '=', want
    if isinstance(want, str):
        m = re.match(r'(<=|>=|<>|=|<|>)(.*)', want, re.S)
        if m:
            op, goal = m.groups()
        try:
            goal = float(goal)
        except ValueError:
            pass
    if isinstance(goal, str) and re.search(r'[*?~]', goal):
        if op not in ('=', '<>'):
            raise Unsupported('wildcard in a comparison')
        pattern = re.compile(''.join(
            re.escape(p[1]) if len(p) == 2 else {'*': '.*', '?': '.'}.get(p, re.escape(p))
            for p in re.findall(r'~[*?~]|.', goal, re.S)), re.S | re.I)
        return lambda v: (isinstance(v, str) and bool(pattern.fullmatch(v))) == (op == '=')

    def test(v):
        if isinstance(v, XlError):
            return False
        if isinstance(goal, float) and not isinstance(goal, bool):
            if isinstance(v, str) and op == '=':
                try:
                    return float(v) == goal
                except ValueError:
                    return False
            if v is None or isinstance(v, (str, bool)):
                return op == '<>'
        elif v is None:
            return (op == '=' and goal == '') or (op == '<>' and goal != '')
        return compare(op, v, goal)
    return test


def matching(model, tab, pairs):
    """Positions that satisfy every (range, criterion) pair."""
    keep = None
    for rng, crit in pairs:
        want = model.run(crit, tab)
        if isinstance(want, list) and len(want) > 1:
            raise Unsupported('a list of criteria')
        test = criterion(model.scalar(want))
        flags = [test(v) for v in many(model, tab, rng)]
        if keep is not None and len(keep) != len(flags):
            raise XlError('#VALUE!')
        keep = flags if keep is None else [a and b for a, b in zip(keep, flags)]
    return keep


def total(values, keep):
    out = []
    for v, k in zip(values, keep):
        if k:
            if isinstance(v, XlError):
                raise v
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                out.append(float(v))
    return out


def fn_conditional(average, several):
    def run(model, tab, args):
        if several:
            keep = matching(model, tab, list(zip(args[1::2], args[2::2])))
            values = many(model, tab, args[0])
        else:
            keep = matching(model, tab, [(args[0], args[1])])
            values = many(model, tab, args[2] if len(args) > 2 else args[0])
        if len(values) != len(keep):
            raise Unsupported('sum range of a different size from its criteria range')
        picked = total(values, keep)
        if average:
            if not picked:
                raise XlError('#DIV/0!')
            return sum(picked) / len(picked)
        return sum(picked)
    return run


def fn_average_weighted(model, tab, args):
    top = bottom = 0.0
    for a, b in zip(args[::2], args[1::2]):
        values, weights = many(model, tab, a), many(model, tab, b)
        if len(values) != len(weights):
            raise XlError('#VALUE!')
        for v, w in zip(values, weights):
            for x in (v, w):
                if isinstance(x, XlError):
                    raise x
            if v is None and w:
                raise XlError('#VALUE!')
            if isinstance(v, (int, float)) and isinstance(w, (int, float)):
                top, bottom = top + v * w, bottom + w
    if bottom == 0:
        raise XlError('#DIV/0!')
    return top / bottom


def fn_averagea(model, tab, args):
    values = [v for a in args for v in many(model, tab, a) if v is not None]
    for v in values:
        if isinstance(v, XlError):
            raise v
    if not values:
        raise XlError('#DIV/0!')
    return sum(0.0 if isinstance(v, str) else float(v) for v in values) / len(values)


def fn_extreme(pick):
    def run(model, tab, args):
        keep = matching(model, tab, list(zip(args[1::2], args[2::2])))
        values = many(model, tab, args[0])
        if len(values) != len(keep):
            raise XlError('#VALUE!')
        return pick(total(values, keep), default=0.0)
    return run


def fn_geomean(model, tab, args):
    values = list(numbers(model, tab, args))
    if not values or min(values) <= 0:
        raise XlError('#NUM!')
    return math.exp(math.fsum(map(math.log, values)) / len(values))


def fn_line(part):
    """SLOPE and INTERCEPT of the least-squares line through (known x, known y)."""
    def run(model, tab, args):
        ys, xs = many(model, tab, args[0]), many(model, tab, args[1])
        if len(ys) != len(xs):
            raise XlError('#N/A')
        for v in ys + xs:
            if isinstance(v, XlError):
                raise v
        points = [(float(x), float(y)) for x, y in zip(xs, ys)
                  if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (x, y))]
        if not points:
            raise XlError('#DIV/0!')
        mx, my = (sum(p[i] for p in points) / len(points) for i in (0, 1))
        spread = sum((x - mx) ** 2 for x, _ in points)
        if spread == 0:
            raise XlError('#DIV/0!')
        slope = sum((x - mx) * (y - my) for x, y in points) / spread
        return slope if part == 'slope' else my - slope * mx
    return run


def fn_switch(model, tab, args):
    subject, rest = model.operand(model.run(args[0], tab)), args[1:]
    pairs, default = list(zip(rest[::2], rest[1::2])), rest[-1] if len(rest) % 2 else None

    def pick(v):
        if isinstance(v, XlError):
            raise v
        for case, result in pairs:
            if compare('=', v, model.scalar(model.run(case, tab))):
                return result
        if default is None:
            raise XlError('#N/A')
        return default
    if not isinstance(subject, list):
        return model.run(pick(subject), tab)
    out, results = [], {}
    for i, v in enumerate(subject):
        try:
            node = pick(v)
            if id(node) not in results:
                results[id(node)] = model.operand(model.run(node, tab))
            found = results[id(node)]
            out.append(found[i] if isinstance(found, list) else found)
        except XlError as e:
            out.append(e)
    if isinstance(out[0], XlError):
        raise out[0]
    return out


def fn_xmatch(model, tab, args):
    if num(one(model, tab, args, 2, 0.0)) != 0 or num(one(model, tab, args, 3, 1.0)) != 1:
        raise Unsupported('XMATCH with approximate matching or another search order')
    return fn_match(model, tab, [args[0], args[1], ('lit', 0.0)])


def fn_isblank(model, tab, args):
    try:
        return one(model, tab, args, 0) is None
    except XlError:
        return False


def fn_isna(model, tab, args):
    try:
        v = model.operand(model.run(args[0], tab))
    except XlError as e:
        return str(e) == '#N/A'
    return [isinstance(x, XlError) and str(x) == '#N/A' for x in v] if isinstance(v, list) else False


def fn_place(axis):
    """COLUMN and ROW, of a reference or of the cell that holds the formula."""
    def run(model, tab, args):
        if not args:
            return float(xlsx.split_ref(model.at[-1])[axis])
        v = model.run(args[0], tab)
        if not isinstance(v, Range):
            raise Unsupported('ROW or COLUMN of something other than a range')
        return float((v.c1, v.r1)[axis])
    return run


def fn_address(model, tab, args):
    row, col, kind = (int(num(one(model, tab, args, i, 1.0))) for i in range(3))
    if kind not in (1, 2, 3, 4) or not one(model, tab, args, 3, True):
        raise Unsupported('ADDRESS in another notation')
    sheet = one(model, tab, args, 4)
    prefix = "'" + text(sheet).replace("'", "''") + "'!" if sheet else ''
    return f"{prefix}{'$' if kind in (1, 3) else ''}{xlsx.num_to_col(col)}{'$' if kind in (1, 2) else ''}{row}"


def fn_indirect(model, tab, args):
    try:
        node = Parser(lex(text(one(model, tab, args, 0)))).parse()
    except Unsupported:
        raise XlError('#REF!')
    if node[0] != 'ref':
        raise XlError('#REF!')
    return model.run(node, tab)


def fn_percentile(model, tab, args):
    values, k = sorted(numbers(model, tab, args[:1])), num(one(model, tab, args, 1))
    if not values or not 0 <= k <= 1:
        raise XlError('#NUM!')
    at = k * (len(values) - 1)
    low = math.floor(at)
    return values[low] + (at - low) * (values[min(low + 1, len(values) - 1)] - values[low])


def fn_normdist(model, tab, args):
    x, mean, sd = (num(one(model, tab, args, i)) for i in range(3))
    if sd <= 0:
        raise XlError('#NUM!')
    z = (x - mean) / sd
    if one(model, tab, args, 3, True):
        return math.erfc(-z / math.sqrt(2)) / 2
    return math.exp(-z * z / 2) / (sd * math.sqrt(2 * math.pi))


def fn_mid(model, tab, args):
    start, length = int(num(one(model, tab, args, 1))), int(num(one(model, tab, args, 2)))
    if start < 1 or length < 0:
        raise XlError('#VALUE!')
    return text(one(model, tab, args, 0))[start - 1:start - 1 + length]


def fn_stdev(model, tab, args):
    values = list(numbers(model, tab, args))
    if len(values) < 2:
        raise XlError('#DIV/0!')
    mean = math.fsum(values) / len(values)
    return math.sqrt(math.fsum((v - mean) ** 2 for v in values) / (len(values) - 1))


def fn_count(kinds):
    def run(model, tab, args):
        values = [v for a in args for v in many(model, tab, a)]
        return float(sum(1 for v in values if kinds(v)))
    return run


def fn_median(model, tab, args):
    values = sorted(numbers(model, tab, args))
    if not values:
        raise XlError('#NUM!')
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2


def rounded(x, digits, how):
    shift = 10.0 ** digits
    scaled = abs(x) * shift
    near = round(scaled)
    scaled = float(near) if math.isclose(scaled, near, rel_tol=1e-14, abs_tol=1e-12) else scaled
    n = math.floor(scaled + 0.5) if how == 'near' else math.ceil(scaled) if how == 'up' else math.floor(scaled)
    return math.copysign(n / shift, x) if n else 0.0


def fn_round(how):
    return lambda m, t, a: rounded(num(one(m, t, a, 0)), int(num(one(m, t, a, 1, 0.0))), how)


def fn_mround(model, tab, args):
    x, step = num(one(model, tab, args, 0)), num(one(model, tab, args, 1))
    return 0.0 if step == 0 else rounded(x / step, 0, 'near') * step


def fn_log(model, tab, args):
    x, base = num(one(model, tab, args, 0)), num(one(model, tab, args, 1, 10.0))
    if x <= 0 or base <= 0 or base == 1:
        raise XlError('#NUM!')
    return math.log(x, base)


def fn_n(model, tab, args):
    def plain(v):
        return v if isinstance(v, XlError) else float(v) if isinstance(v, (int, float)) else 0.0
    v = model.operand(model.run(args[0], tab))
    return [plain(x) for x in v] if isinstance(v, list) else plain(v)


def fn_isnumber(model, tab, args):
    def check(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    try:
        v = model.operand(model.run(args[0], tab))
    except XlError:
        return False
    return [check(x) for x in v] if isinstance(v, list) else check(v)


def fn_istext(model, tab, args):
    try:
        return isinstance(one(model, tab, args, 0), str)
    except XlError:
        return False


def fn_ifs(model, tab, args):
    for cond, then in zip(args[::2], args[1::2]):
        c = model.scalar(model.run(cond, tab))
        if isinstance(c, str):
            raise XlError('#VALUE!')
        if c:
            return model.run(then, tab)
    raise XlError('#N/A')


def fn_product(model, tab, args):
    values = list(numbers(model, tab, args))
    return math.prod(values) if values else 0.0


def fn_rows(model, tab, args):
    v = model.run(args[0], tab)
    if not isinstance(v, Range):
        raise Unsupported('ROWS of something other than a range')
    return float(v.r2 - v.r1 + 1)


def each(fn):
    """A one-argument function that maps over a range or array cell by cell."""
    def run(model, tab, args):
        v = model.operand(model.run(args[0], tab))
        if not isinstance(v, list):
            return fn(v)
        out = []
        for x in v:
            try:
                if isinstance(x, XlError):
                    raise x
                out.append(fn(x))
            except XlError as e:
                out.append(e)
        return out
    return run


def ln(v):
    if num(v) <= 0:
        raise XlError('#NUM!')
    return math.log(num(v))


def year(v):
    if isinstance(v, str) and v != '':
        raise XlError('#VALUE!')
    return float((datetime.date(1899, 12, 30) + datetime.timedelta(days=int(num(v)))).year)


def fn_xlookup(model, tab, args):
    needle = one(model, tab, args, 0)
    keys, found = model.run(args[1], tab), model.run(args[2], tab)
    if not isinstance(keys, Range) or not isinstance(found, Range):
        raise Unsupported('XLOOKUP over a non-range')
    if num(one(model, tab, args, 4, 0.0)) != 0 or num(one(model, tab, args, 5, 1.0)) != 1:
        raise Unsupported('XLOOKUP with approximate matching or another search order')
    down = keys.c1 == keys.c2
    n = keys.r2 - keys.r1 + 1 if down else keys.c2 - keys.c1 + 1
    if (found.c1 != found.c2) if down else (found.r1 != found.r2):
        raise Unsupported('XLOOKUP returning several cells')
    if (found.r2 - found.r1 + 1 if down else found.c2 - found.c1 + 1) != n:
        raise XlError('#VALUE!')
    for i in range(n):
        try:
            v = model.value(keys.tab, f'{xlsx.num_to_col(keys.c1 + (0 if down else i))}{keys.r1 + (i if down else 0)}')
        except XlError:
            continue
        if v is not None and compare('=', v, needle):
            return model.value(found.tab, f'{xlsx.num_to_col(found.c1 + (0 if down else i))}{found.r1 + (i if down else 0)}')
    if len(args) > 3 and args[3] != ('lit', None):
        return model.run(args[3], tab)
    raise XlError('#N/A')


def fn_search(model, tab, args):
    needle, first = text(one(model, tab, args, 0, '')).lower(), int(num(one(model, tab, args, 2, 1.0))) - 1
    if re.search(r'[*?~]', needle):
        raise Unsupported('wildcard in SEARCH')

    def find(hay):
        at = -1 if isinstance(hay, XlError) else text(hay).lower().find(needle, first)
        return XlError('#VALUE!') if at < 0 else at + 1.0
    hays = model.operand(model.run(args[1], tab))
    if isinstance(hays, list):
        return [find(h) for h in hays]
    found = find(hays)
    if isinstance(found, XlError):
        raise found
    return found


def fn_rank(model, tab, args):
    x = num(one(model, tab, args, 0))
    values = [float(v) for v in many(model, tab, args[1]) if isinstance(v, (int, float)) and not isinstance(v, bool)]
    if x not in values:
        raise XlError('#N/A')
    ascending = num(one(model, tab, args, 2, 0.0)) != 0
    return 1.0 + sum(1 for v in values if (v < x if ascending else v > x))


def fn_step(how):
    def run(model, tab, args):
        x, step = num(one(model, tab, args, 0)), num(one(model, tab, args, 1, 1.0))
        return 0.0 if step == 0 else rounded(x / step, 0, how) * step
    return run


def fn_vlookup(model, tab, args):
    needle, rng = one(model, tab, args, 0), model.run(args[1], tab)
    if not isinstance(rng, Range):
        raise Unsupported('VLOOKUP over a non-range')
    if one(model, tab, args, 3, True):
        raise Unsupported('VLOOKUP with approximate matching')
    col = rng.c1 + int(num(one(model, tab, args, 2))) - 1
    if col > rng.c2:
        raise XlError('#REF!')
    for r in range(rng.r1, rng.r2 + 1):
        try:
            v = model.value(rng.tab, f'{xlsx.num_to_col(rng.c1)}{r}')
        except XlError:
            continue
        if v is not None and compare('=', v, needle):
            return model.value(rng.tab, f'{xlsx.num_to_col(col)}{r}')
    raise XlError('#N/A')


def fn_array_constrain(model, tab, args):
    if num(one(model, tab, args, 1)) != 1 or num(one(model, tab, args, 2)) != 1:
        raise Unsupported('ARRAY_CONSTRAIN to more than one cell')
    v = model.run(args[0], tab)
    return next(iter(model.cells(v))) if isinstance(v, Range) else model.scalar(v)


def fn_logical(combine):
    def run(model, tab, args):
        values = [v for a in args for v in many(model, tab, a) if v is not None and not isinstance(v, str)]
        for v in values:
            if isinstance(v, XlError):
                raise v
        return combine(bool(v) for v in values)
    return run


FUNCTIONS = {
    'SUM': lambda m, t, a: sum(numbers(m, t, a)),
    'AVERAGE': fn_average,
    'MIN': lambda m, t, a: min(numbers(m, t, a), default=0.0),
    'MAX': lambda m, t, a: max(numbers(m, t, a), default=0.0),
    'IF': fn_if,
    'IFERROR': fn_iferror,
    'IFNA': fn_ifna,
    'FILTER': fn_filter,
    'SUMPRODUCT': fn_sumproduct,
    'MATCH': fn_match,
    'INDEX': fn_index,
    'LN': each(ln),
    'PV': fn_pv,
    'FV': fn_fv,
    'NPV': fn_npv,
    'MAXIFS': fn_extreme(max),
    'MINIFS': fn_extreme(min),
    'GEOMEAN': fn_geomean,
    'STDEV': fn_stdev,
    'STDEV.S': fn_stdev,
    'SLOPE': fn_line('slope'),
    'INTERCEPT': fn_line('intercept'),
    'SWITCH': fn_switch,
    'XMATCH': fn_xmatch,
    'ISBLANK': fn_isblank,
    'ISNA': fn_isna,
    'COLUMN': fn_place(0),
    'ROW': fn_place(1),
    'ADDRESS': fn_address,
    'INDIRECT': fn_indirect,
    'PERCENTILE': fn_percentile,
    'NORMDIST': fn_normdist,
    'NORM.DIST': fn_normdist,
    'MID': fn_mid,
    'ABS': each(lambda v: abs(num(v))),
    'SQRT': lambda m, t, a: math.sqrt(num(m.scalar(m.run(a[0], t)))),
    'EXP': each(lambda v: math.exp(num(v))),
    'POWER': lambda m, t, a: m.apply('^', one(m, t, a, 0), one(m, t, a, 1)),
    'PRODUCT': fn_product,
    'IFS': fn_ifs,
    'ISTEXT': fn_istext,
    'ROWS': fn_rows,
    'YEAR': each(year),
    'XLOOKUP': fn_xlookup,
    'SUMIF': fn_conditional(False, False),
    'SUMIFS': fn_conditional(False, True),
    'AVERAGEIF': fn_conditional(True, False),
    'AVERAGEIFS': fn_conditional(True, True),
    'COUNTIF': lambda m, t, a: float(sum(matching(m, t, [(a[0], a[1])]))),
    'COUNTIFS': lambda m, t, a: float(sum(matching(m, t, list(zip(a[::2], a[1::2]))))),
    'COUNT': fn_count(lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)),
    'COUNTA': fn_count(lambda v: v is not None),
    'AVERAGE.WEIGHTED': fn_average_weighted,
    'AVERAGEA': fn_averagea,
    'MEDIAN': fn_median,
    'ROUND': fn_round('near'),
    'ROUNDUP': fn_round('up'),
    'ROUNDDOWN': fn_round('down'),
    'MROUND': fn_mround,
    'LOG': fn_log,
    'RANK': fn_rank,
    'SEARCH': fn_search,
    'FLOOR': fn_step('down'),
    'CEILING': fn_step('up'),
    'INT': lambda m, t, a: float(math.floor(num(one(m, t, a, 0)))),
    'LEN': lambda m, t, a: float(len(text(one(m, t, a, 0)))),
    'N': fn_n,
    'VLOOKUP': fn_vlookup,
    'ARRAY_CONSTRAIN': fn_array_constrain,
    'ARRAYFORMULA': lambda m, t, a: m.run(a[0], t),
    'ISNUMBER': fn_isnumber,
    'HYPERLINK': lambda m, t, a: one(m, t, a, 1, one(m, t, a, 0)),
    'CONCATENATE': lambda m, t, a: ''.join(text(m.scalar(m.run(x, t))) for x in a),
    'LEFT': lambda m, t, a: text(one(m, t, a, 0))[:int(num(one(m, t, a, 1, 1.0)))],
    'RIGHT': lambda m, t, a: text(one(m, t, a, 0))[-int(num(one(m, t, a, 1, 1.0))):],
    'AND': fn_logical(all),
    'OR': fn_logical(any),
    'NOT': lambda m, t, a: not one(m, t, a, 0),
}


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return math.isclose(a, b, rel_tol=1e-7, abs_tol=1e-12)
    if a is None or b is None:
        return (a or '') == (b or '') or (a or 0) == (b or 0)
    return a == b


def safe_value(model, tab, ref):
    try:
        return model.value(tab, ref)
    except XlError as e:
        return str(e)
    except RecursionError:
        return '#DEPTH!'


def expand(address, default_tab=None):
    tab, ref = workbook.parse_address(address, default_tab)
    if ':' in ref:
        a, b = ref.split(':')
        (c1, r1), (c2, r2) = xlsx.split_ref(a), xlsx.split_ref(b)
        return [(tab, f'{xlsx.num_to_col(c)}{r}') for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)]
    return [(tab, ref)]


def show(v):
    if isinstance(v, float):
        return f'{v:.10g}'
    return '' if v is None else str(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('target_dir')
    ap.add_argument('--set', action='append', nargs='+', default=[], metavar="'Tab!A1=<formula or value>'")
    ap.add_argument('--watch', action='append', nargs='+', default=[], metavar="'Tab!A1[:B2]'")
    args = ap.parse_args()
    args.set = [x for group in args.set for x in group]
    args.watch = [x for group in args.watch for x in group]

    meta, tabs = workbook.load(args.target_dir)
    model = Model(tabs, [re.sub(r' \([0-9]+ cells\)$', '', t) for t in meta.get('omitted_tabs', [])],
                  meta.get('names'))

    if not args.set and args.watch:
        for tab, ref in [addr for w in args.watch for addr in expand(w)]:
            if tab not in tabs:
                sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
            print(f'{tab}!{ref}  {show(safe_value(model, tab, ref))}')
        return

    if not args.set:
        checked = wrong = 0
        for tab, cells in tabs.items():
            for ref, cell in cells.items():
                if cell['f'] is None:
                    continue
                got = safe_value(model, tab, ref)
                if (tab, ref) in model.unsupported:
                    continue
                checked += 1
                stored = cell['v']
                residue = isinstance(got, float) and isinstance(stored, float) and 0 in (got, stored) and abs(got - stored) < 1e-6
                if not same(got, stored) and not residue:
                    wrong += 1
                    if wrong <= 40:
                        print(f"DIFF {tab}!{ref}  stored={show(stored)}  recalculated={show(got)}  ={cell['f'][:100]}")
        kinds = {}
        for reason in model.unsupported.values():
            kinds[reason] = kinds.get(reason, 0) + 1
        merged = {}
        for reason, n in kinds.items():
            key = 'whole-row references such as $2:$2' if reason.startswith('cannot read') else reason
            merged[key] = merged.get(key, 0) + n
        for reason, n in sorted(merged.items(), key=lambda x: -x[1]):
            print(f'  unsupported: {reason} x{n}')
        print(f'{checked} formulas recalculated, {wrong} differ from the stored value, '
              f'{len(model.unsupported)} kept their stored value (unsupported)')
        sys.exit(1 if wrong else 0)

    if not args.watch:
        sys.exit("--set needs at least one --watch 'Tab!A1[:B2]' to report on")
    watch = [addr for w in args.watch for addr in expand(w)]
    for tab, _ in watch:
        if tab not in tabs:
            sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
    before = {a: safe_value(model, *a) for a in watch}
    for item in args.set:
        address, content = item.split('=', 1)
        targets = expand(address)
        tab = targets[0][0]
        if tab not in tabs:
            sys.exit(f'unknown tab {tab!r}; tabs are: {", ".join(tabs)}')
        if content.startswith('='):
            try:
                Parser(lex(content[1:])).parse()
            except Unsupported as e:
                sys.exit(f'cannot use the formula given for {address}: {e}\n'
                         f'  received: {content}\n'
                         '  (if $ signs are missing, quote the argument with single quotes)')
        else:
            try:
                content = float(content)
            except ValueError:
                pass
        c0, r0 = xlsx.split_ref(targets[0][1])
        for _, ref in targets:
            c, r = xlsx.split_ref(ref)
            filled = content
            if isinstance(content, str) and content.startswith('='):
                filled = '=' + xlsx.shift_formula(content[1:], c - c0, r - r0)
            model.set(tab, ref, filled)
        if len(targets) > 1:
            how = 'filling the formula across as a spreadsheet would' if isinstance(content, str) and content.startswith('=') else 'all to the same value'
            print(f'set {len(targets)} cells {address.strip()}, {how}')
    for a in watch:
        after = safe_value(model, *a)
        b = before[a]
        change = ''
        if isinstance(b, float) and isinstance(after, float) and b != 0:
            change = f'  ({100 * (after - b) / abs(b):+.3g}% of the original magnitude)'
        mark = '  ' if same(b, after) else '* '
        print(f'{mark}{a[0]}!{a[1]}  {show(b)} -> {show(after)}{change}')
    if model.unsupported:
        changed = set(model.overrides)
        seen = {}

        def downstream(key):
            if key in seen:
                return seen[key]
            seen[key] = False
            if key in changed:
                seen[key] = True
                return True
            cell = tabs.get(key[0], {}).get(key[1])
            if cell and cell['f'] is not None:
                for t, c1, r1, c2, r2 in workbook.references(cell['f'], key[0]):
                    if r1 is None or t not in tabs or (c2 - c1 + 1) * (r2 - r1 + 1) > 5000:
                        continue
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            if downstream((t, f'{xlsx.num_to_col(c)}{r}')):
                                seen[key] = True
                                return True
            return False
        affected = [k for k in model.unsupported if downstream(k)]
        if affected:
            shown = ', '.join(f'{t}!{r}' for t, r in affected[:5])
            print(f'note: {len(affected)} formula(s) that depend on what you changed could not be recomputed and kept their '
                  f'stored values ({shown}{"..." if len(affected) > 5 else ""}), so the change shown may be understated.')

if __name__ == '__main__':
    sys.setrecursionlimit(200000)
    threading.stack_size(512 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()
