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
  | (?P<cell>\$?[A-Za-z]{1,3}\$?[0-9]+(?![\w(.]))
  | (?P<cols>\$?[A-Za-z]{1,3}:\$?[A-Za-z]{1,3}(?![\w(.]))
  | (?P<rows>\$?[0-9]+:\$?[0-9]+(?![\w(.]))
  | (?P<name>[A-Za-z_][\w.]*)
  | (?P<num>[0-9]+(?:\.[0-9]*)?(?:[eE][+-]?[0-9]+)?|\.[0-9]+(?:[eE][+-]?[0-9]+)?)
  | (?P<op><=|>=|<>|[-+*/^&=<>%(),:;])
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


class Model:
    def __init__(self, tabs):
        self.tabs = tabs
        self.overrides = {}
        self.memo = {}
        self.unsupported = {}
        self.parsed = {}
        self.max_row = {t: max((xlsx.split_ref(r)[1] for r in c), default=1) for t, c in tabs.items()}
        self.max_col = {t: max((xlsx.split_ref(r)[0] for r in c), default=1) for t, c in tabs.items()}

    def set(self, tab, ref, content):
        self.overrides[(tab, ref)] = content
        self.memo.clear()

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
            const = cell['v'] if cell else None
        if formula is None:
            v = const
        else:
            self.memo[key] = XlError('#CYCLE!')
            try:
                v = self.scalar(self.evaluate(xlsx.logical(formula), tab), tab, ref)
            except XlError as e:
                v = e
            except Unsupported as e:
                self.unsupported[key] = str(e)
                v = cell['v'] if cell else None
                if cell and cell['t'] == 'e':
                    v = XlError(str(cell['v']))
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

    def operand(self, v):
        """A multi-cell range or an array stays a list; anything else becomes one value."""
        if isinstance(v, Range) and not (v.c1 == v.c2 and v.r1 == v.r2):
            return list(self.cells_or_errors(v))
        if isinstance(v, list):
            return v
        return self.scalar(v)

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
        kind = node[0]
        if kind == 'lit':
            return node[1]
        if kind == 'ref':
            _, sheet, c1, r1, c2, r2 = node
            sheet = sheet or tab
            if sheet not in self.tabs:
                raise XlError('#REF!')
            if r1 is None:
                r1, r2 = 1, self.max_row[sheet]
            if c1 is None:
                c1, c2 = 1, self.max_col[sheet]
            return Range(sheet, c1, r1, c2, r2)
        if kind == 'neg':
            return -num(self.scalar(self.run(node[1], tab)))
        if kind == 'pct':
            return num(self.scalar(self.run(node[1], tab))) / 100
        if kind == 'bin':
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
                return out
            return self.apply(op, a, b)
        if kind == 'call':
            name = node[1].upper()
            if name not in FUNCTIONS:
                raise Unsupported(f'function {node[1]}')
            return FUNCTIONS[name](self, tab, node[2])
        raise Unsupported(str(kind))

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
        if kind == 'op' and t == '(':
            node = self.comparison()
            self.take(')')
            return node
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
                return ('call', t, args)
            if t.upper() in ('TRUE', 'FALSE'):
                return ('lit', t.upper() == 'TRUE')
            raise Unsupported(f'name {t}')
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


def fn_ln(model, tab, args):
    x = num(model.scalar(model.run(args[0], tab)))
    if x <= 0:
        raise XlError('#NUM!')
    return math.log(x)


def fn_pv(model, tab, args):
    vals = [num(model.scalar(model.run(a, tab))) for a in args]
    rate, nper, pmt = vals[0], vals[1], vals[2]
    fv = vals[3] if len(vals) > 3 else 0.0
    due = vals[4] if len(vals) > 4 else 0.0
    if rate == 0:
        return -(fv + pmt * nper)
    growth = (1 + rate) ** nper
    return -(fv + pmt * (1 + rate * due) * (growth - 1) / rate) / growth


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
    'LN': fn_ln,
    'PV': fn_pv,
    'ABS': lambda m, t, a: abs(num(m.scalar(m.run(a[0], t)))),
    'SQRT': lambda m, t, a: math.sqrt(num(m.scalar(m.run(a[0], t)))),
    'EXP': lambda m, t, a: math.exp(num(m.scalar(m.run(a[0], t)))),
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
    model = Model(tabs)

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
                if not same(got, stored):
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
