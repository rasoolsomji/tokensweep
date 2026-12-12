"""Choose what to work on next in a target.

    python3 pick.py <target-dir>            a unit to audit: fewest completed passes, ties at random
    python3 pick.py <target-dir> --review --model NAME [ID ...]
                                            a finding to check: fewest reviews, ties at random. Findings written
                                            or already reviewed by the model NAME are left out, as are any ids given
    python3 pick.py targets                 the same two choices across every active target; the answer names the target.
    python3 pick.py targets --review --model NAME
    python3 pick.py <target-dir> --status   coverage and review counts for everything
    python3 pick.py <target-dir> --unit ID  details of one named unit
    python3 pick.py <target-dir> --existing 'Tab!A1:B2' ...   findings already filed on cells that overlap these
"""
import glob
import json
import os
import random
import sys

sys.dont_write_bytecode = True


def load(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except (ValueError, OSError):
        return {}


def active_targets(root):
    out = []
    for path in sorted(glob.glob(os.path.join(root, '*', 'target.json'))):
        about = load(path)
        if about.get('status') == 'active':
            out.append((os.path.dirname(path), about.get('priority', 1)))
    return out


def completed_passes(target, units):
    passes = {u['id']: 0 for u in units}
    for path in glob.glob(os.path.join(target, 'coverage', '*.json')):
        rec = load(path)
        if rec.get('completed') and rec.get('unit') in passes:
            passes[rec['unit']] += 1
    return passes


def by(rec):
    agent = rec.get('agent')
    return str(agent.get('model', '')).strip().lower() if isinstance(agent, dict) else ''


def across(root, mode, rest):
    pool = []
    if mode == '--review':
        if '--model' not in rest[:-1]:
            sys.exit("--review across targets needs --model '<your model name>'")
        model = rest[rest.index('--model') + 1].strip().lower()
        for target, _ in active_targets(root):
            for path in glob.glob(os.path.join(target, 'findings', '*.json')):
                rec, fid = load(path), os.path.basename(path)[:-5]
                reviews = [load(p) for p in glob.glob(os.path.join(target, 'reviews', fid, '*.json'))]
                if rec.get('claim') and rec.get('explanation') and model not in [by(r) for r in [rec, *reviews]]:
                    pool.append((len(reviews), target, fid))
        if not pool:
            sys.exit('nothing left for you to review in any active target')
        fewest = min(p[0] for p in pool)
        _, target, fid = random.choice([p for p in pool if p[0] == fewest])
        print(json.dumps({'target': target, 'finding': fid, 'file': f'findings/{fid}.json', 'existing_reviews': fewest}, indent=1))
        return
    if mode != '--audit':
        sys.exit(f'{mode} needs one target, not the whole folder')
    for target, priority in active_targets(root):
        units = load(os.path.join(target, 'units.json'))
        passes = completed_passes(target, units)
        pool += [((passes[u['id']], priority), target, u) for u in units if u['kind'] == 'formulas']
    first = min(p[0] for p in pool)
    (done, _), target, unit = random.choice([p for p in pool if p[0] == first])
    print(json.dumps(dict({'target': target}, **unit, completed_passes=done), indent=1))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    target = sys.argv[1].rstrip('/')
    mode = sys.argv[2] if len(sys.argv) > 2 else '--audit'
    if os.path.basename(os.path.abspath(target)) == 'targets':
        return across(target, mode, sys.argv[3:])
    units = load(os.path.join(target, 'units.json'))
    passes = completed_passes(target, units)
    findings = {os.path.basename(p)[:-5]: load(p) for p in glob.glob(os.path.join(target, 'findings', '*.json'))}
    findings = {fid: rec for fid, rec in findings.items() if rec.get('claim') and rec.get('explanation')}
    reviews = {fid: [load(p) for p in glob.glob(os.path.join(target, 'reviews', fid, '*.json'))] for fid in findings}

    if mode == '--status':
        print('unit'.ljust(46), 'kind'.ljust(9), 'passes')
        for u in units:
            print(u['id'].ljust(46), u['kind'].ljust(9), passes[u['id']])
        print()
        print('finding'.ljust(60), 'confirmed refuted unclear')
        for fid in sorted(findings):
            v = [r.get('verdict') for r in reviews[fid]]
            print(fid.ljust(60), str(v.count('confirmed')).ljust(9), str(v.count('refuted')).ljust(7), v.count('unclear'))
        return

    if mode == '--existing':
        import re

        def span(text):
            """'I66:AB66' -> (col1, row1, col2, row2), or None."""
            parts = re.findall(r'([A-Za-z]{1,3})([0-9]+)', text.replace('$', ''))
            if not parts:
                return None

            def num(col):
                n = 0
                for ch in col.upper():
                    n = n * 26 + ord(ch) - 64
                return n
            cols = [num(c) for c, _ in parts]
            rows = [int(r) for _, r in parts]
            return min(cols), min(rows), max(cols), max(rows)

        hits = []
        for wanted in sys.argv[3:]:
            tab, _, ref = wanted.rpartition('!')
            tab, want = tab.strip("'"), span(ref)
            if not want:
                continue
            for fid, rec in sorted(findings.items()):
                for address in [str(c) for c in rec.get('cells', [])]:
                    t, _, r = address.rpartition('!')
                    have = span(r)
                    if t.strip("'") == tab and have and not (
                            want[2] < have[0] or want[0] > have[2] or want[3] < have[1] or want[1] > have[3]):
                        line = f'{fid} ({address}): {" ".join(str(rec.get("claim", "")).split())[:400]}'
                        if line not in hits:
                            hits.append(line)
                        break
        print('\n'.join(hits) if hits else 'no finding is filed on those cells')
        sys.exit(3 if hits else 0)

    if mode == '--unit':
        wanted = [u for u in units if u['id'] == (sys.argv[3] if len(sys.argv) > 3 else '')]
        if not wanted:
            sys.exit('unknown unit; see --status')
        print(json.dumps(dict(wanted[0], completed_passes=passes[wanted[0]['id']]), indent=1))
        return

    if mode == '--review':
        if not findings:
            sys.exit('no findings to review yet')
        fewest = min(len(r) for r in reviews.values())
        rest = sys.argv[3:]
        model = None
        if '--model' in rest:
            i = rest.index('--model')
            model = rest[i + 1].strip().lower() if i + 1 < len(rest) else None
            rest = rest[:i] + rest[i + 2:]
        skip = set(rest)
        if model:
            skip |= {f for f, rec in findings.items() if by(rec) == model}
            skip |= {f for f, rs in reviews.items() if any(by(r) == model for r in rs)}
        pool = {f: r for f, r in reviews.items() if f not in skip}
        if not pool:
            sys.exit('nothing left for you to review in this target')
        fewest = min(len(r) for r in pool.values())
        fid = random.choice([f for f, r in pool.items() if len(r) == fewest])
        print(json.dumps({'finding': fid, 'file': f'findings/{fid}.json', 'existing_reviews': fewest}, indent=1))
        return

    formula_units = [u for u in units if u['kind'] == 'formulas'] or units
    fewest = min(passes[u['id']] for u in formula_units)
    unit = random.choice([u for u in formula_units if passes[u['id']] == fewest])
    print(json.dumps(dict(unit, completed_passes=fewest), indent=1))


if __name__ == '__main__':
    main()
