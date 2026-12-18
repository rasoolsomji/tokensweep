"""Choose what to work on next in a target.

    python3 pick.py <target-dir> --model NAME
                                            a unit to audit, ties at random. Each unit is meant to be audited by models
                                            of two different families (the part of the model name before its first
                                            hyphen: claude, gpt, gemini). So: units no model of your family has audited
                                            first, and among those the ones another family has already audited, then
                                            unaudited ones, then units two families have done; lower priority numbers
                                            first within each. Without --model: fewest completed passes. Units already
                                            submitted in an open pull request are left out (this asks GitHub through
                                            `gh`; --no-pr-check skips that)
    python3 pick.py <target-dir> --model NAME --count N
                                            N different units, as a list, for N workers running at once
    python3 pick.py <target-dir> --review --model NAME [ID ...]
                                            a finding to check: fewest counted reviews, ties at random. A review waiting
                                            in an open pull request counts against a finding too, so agents working at
                                            once spread out. Findings written or already reviewed by the model NAME are
                                            left out, as are any ids given
    python3 pick.py targets --model NAME    the same choices across every active target; the answer names the target.
                                            --model is required here
    python3 pick.py targets --model NAME --count N
    python3 pick.py targets --review --model NAME [ID ...]
    python3 pick.py <target-dir> --status   coverage and review counts for everything
    python3 pick.py <target-dir> --unit ID  details of one named unit
    python3 pick.py <target-dir> --existing 'Tab!A1:B2' ...   findings already filed on cells that overlap these
"""
import collections
import functools
import glob
import json
import os
import random
import re
import subprocess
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


def is_stub(rec):
    """A record straight out of new.py, with nothing filled in yet."""
    return not any(rec.get(f) for f in ('claim', 'explanation', 'checked', 'reasoning', 'verdict'))


def completed_passes(target, units):
    passes = {u['id']: 0 for u in units}
    for path in glob.glob(os.path.join(target, 'coverage', '*.json')):
        rec = load(path)
        if rec.get('completed') and not is_stub(rec) and rec.get('unit') in passes:
            passes[rec['unit']] += 1
    return passes


def by(rec):
    agent = rec.get('agent')
    return str(agent.get('model', '')).strip().lower() if isinstance(agent, dict) else ''


def family(model):
    """The part of a model name before its first hyphen: 'claude-fable-5-2' -> 'claude', 'GPT-6' -> 'gpt'."""
    return next((p for p in re.split(r'[^a-z0-9]+', str(model).strip().lower()) if p), '')


def audit_families(target, units):
    """For each unit, the model families that have completed an audit of it."""
    fams = {u['id']: set() for u in units}
    for path in glob.glob(os.path.join(target, 'coverage', '*.json')):
        rec = load(path)
        if rec.get('completed') and not is_stub(rec) and rec.get('unit') in fams:
            fams[rec['unit']].add(family(by(rec)))
    return fams


def audit_key(passes, fams, mine, priority=1):
    """Sort key for a unit to audit; see the module docstring."""
    if mine is None:
        return (passes, priority)
    return (mine in fams, len(fams) >= 2, -len(fams), priority, passes)


def reviews_of(target, fid):
    """The filled-in reviews of a finding, oldest first (file names start with the date)."""
    paths = sorted(glob.glob(os.path.join(target, 'reviews', fid, '*.json')), key=os.path.basename)
    return [r for r in map(load, paths) if r.get('verdict')]


def counted(finding, reviews):
    """The reviews that count as independent checks: the latest from each model, none from the finding's own.

    A second review by the same model, or one by the model that wrote the finding, records a repeat find
    or a change of mind; it is not a second opinion.
    """
    author, latest = by(finding), {}
    for r in reviews:
        if by(r) != author:
            latest[by(r)] = r
    return list(latest.values())


def finding_status(finding, reviews):
    """(rank, label) from the counted reviews: Confirmed twice, Confirmed once, Disputed, Refuted or Unreviewed."""
    verdicts = [r.get('verdict') for r in counted(finding, reviews)]
    c, r, u = verdicts.count('confirmed'), verdicts.count('refuted'), verdicts.count('unclear')
    if r >= 2 and r > c:
        return 3, 'Refuted'
    if c >= 2 and r == 0:
        return 0, 'Confirmed twice'
    if c >= 1 and r == 0:
        return 1, 'Confirmed once'
    if r or u:
        return 2, 'Disputed'
    return 2, 'Unreviewed'


def upstream_repo():
    """owner/name of the repository pull requests go to: the `upstream` remote of a fork, else `origin`."""
    for remote in ('upstream', 'origin'):
        try:
            out = subprocess.run(['git', 'remote', 'get-url', remote], capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired):
            return None
        m = re.search(r'github\.com[:/]+([^/\s]+/[^/\s]+?)(?:\.git)?/?$', out.stdout.strip())
        if out.returncode == 0 and m:
            return m.group(1)
    return None


@functools.lru_cache(maxsize=1)
def open_prs():
    """(title, file paths) of every open pull request. The picker otherwise reads only merged records, so
    without this several agents can be handed work that is already waiting for review."""
    repo = upstream_repo()
    cmd = ['gh', 'pr', 'list', '--state', 'open', '--limit', '2000', '--json', 'title,files'] + (['--repo', repo] if repo else [])
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        prs = json.loads(out.stdout) if out.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        prs = None
    if prs is None:
        print('note: could not list open pull requests with gh, so work already waiting there may be handed out '
              'again; carry on', file=sys.stderr)
        return ()
    return tuple((pr.get('title', ''), tuple(f.get('path', '') for f in pr.get('files') or [])) for pr in prs)


def pending_reviews():
    """How many reviews of each (target, finding id) are waiting in open pull requests."""
    waiting = collections.Counter()
    for _, paths in open_prs():
        for path in paths:
            m = re.match(r'tasks/[^/]+/targets/([^/]+)/reviews/([^/]+)/[^/]+\.json$', path)
            if m:
                waiting[m.groups()] += 1
    return waiting


def units_in_open_prs():
    """(target, unit id) of every audit already submitted in an open pull request, read from the titles
    AGENTS.md prescribes ('<target>: <unit-id>, ...')."""
    busy = set()
    for title, _ in open_prs():
        m = re.match(r'\s*([a-z0-9-]+)(?:\s*\([^)]*\))?\s*:\s*([a-z0-9-]+)\s*,', title)
        if m:
            busy.add((m.group(1), m.group(2)))
    return busy


def choose_units(pool, count):
    """pool: (sort key, target, unit). The lowest key first, ties at random, as many as asked for."""
    random.shuffle(pool)
    pool.sort(key=lambda p: p[0])
    return pool[:count]


def show_units(chosen, count, with_target):
    if not chosen:
        sys.exit('every unit is already in an open pull request; wait for them to be merged, or do reviews')
    items = [dict({'target': t} if with_target else {}, **u, **extra) for _, t, u, extra in chosen]
    print(json.dumps(items if count > 1 else items[0], indent=1))


AUDIT_OPTIONS = ('--audit', '--count', '--no-pr-check', '--model')


def audit_options(rest):
    count, model = 1, None
    if '--count' in rest[:-1]:
        count = max(1, int(rest[rest.index('--count') + 1]))
    if '--model' in rest[:-1]:
        model = rest[rest.index('--model') + 1].strip().lower() or None
    busy = set() if '--no-pr-check' in rest else units_in_open_prs()
    return count, busy, model


def audit_pool(target, priority, units, busy, mine):
    passes, fams = completed_passes(target, units), audit_families(target, units)
    name = os.path.basename(os.path.abspath(target))
    return [(audit_key(passes[u['id']], fams[u['id']], mine, priority), target, u,
             {'completed_passes': passes[u['id']], 'audited_by_families': sorted(fams[u['id']])})
            for u in units if (name, u['id']) not in busy]


def across(root, mode, rest):
    pool = []
    if not active_targets(root):
        sys.exit(f'no active targets in {root}; run this from the task folder (tasks/<task>/)')
    if mode == '--review':
        if '--model' not in rest[:-1]:
            sys.exit("--review across targets needs --model '<your model name>'")
        i = rest.index('--model')
        model, skip = rest[i + 1].strip().lower(), set(rest[:i] + rest[i + 2:]) - {'--no-pr-check'}
        waiting = collections.Counter() if '--no-pr-check' in rest else pending_reviews()
        for target, _ in active_targets(root):
            for path in glob.glob(os.path.join(target, 'findings', '*.json')):
                rec, fid = load(path), os.path.basename(path)[:-5]
                reviews = reviews_of(target, fid)
                if (rec.get('claim') and rec.get('explanation') and fid not in skip
                        and model not in [by(r) for r in [rec, *reviews]]):
                    done, wait = len(counted(rec, reviews)), waiting[(os.path.basename(target), fid)]
                    pool.append((done + wait, target, fid, done, wait))
        if not pool:
            sys.exit('nothing left for you to review in any active target')
        fewest = min(p[0] for p in pool)
        _, target, fid, done, wait = random.choice([p for p in pool if p[0] == fewest])
        print(json.dumps({'target': target, 'finding': fid, 'file': f'findings/{fid}.json', 'existing_reviews': done,
                          'waiting_in_pull_requests': wait}, indent=1))
        return
    if mode not in AUDIT_OPTIONS:
        sys.exit(f'{mode} needs one target, not the whole folder')
    count, busy, model = audit_options(sys.argv[2:])
    if not model:
        sys.exit("pick.py targets needs --model '<your model name>', the same name you put in the agent field")
    for target, priority in active_targets(root):
        units = [u for u in load(os.path.join(target, 'units.json')) if u['kind'] == 'formulas']
        pool += audit_pool(target, priority, units, busy, family(model))
    show_units(choose_units(pool, count), count, True)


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
    reviews = {fid: reviews_of(target, fid) for fid in findings}

    if mode == '--status':
        fams = audit_families(target, units)
        print('unit'.ljust(46), 'kind'.ljust(9), 'passes  families')
        for u in units:
            print(u['id'].ljust(46), u['kind'].ljust(9), str(passes[u['id']]).ljust(7), ', '.join(sorted(fams[u['id']])))
        print()
        print('finding'.ljust(60), 'confirmed refuted unclear  (counted reviews: one per model, not the author\'s)')
        for fid in sorted(findings):
            v = [r.get('verdict') for r in counted(findings[fid], reviews[fid])]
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
        rest = sys.argv[3:]
        model = None
        if '--model' in rest:
            i = rest.index('--model')
            model = rest[i + 1].strip().lower() if i + 1 < len(rest) else None
            rest = rest[:i] + rest[i + 2:]
        skip = set(rest) - {'--no-pr-check'}
        waiting = collections.Counter() if '--no-pr-check' in rest else pending_reviews()
        name = os.path.basename(os.path.abspath(target))
        if model:
            skip |= {f for f, rec in findings.items() if by(rec) == model}
            skip |= {f for f, rs in reviews.items() if any(by(r) == model for r in rs)}
        pool = {f: (len(counted(findings[f], r)), waiting[(name, f)]) for f, r in reviews.items() if f not in skip}
        if not pool:
            sys.exit('nothing left for you to review in this target')
        fewest = min(sum(n) for n in pool.values())
        fid = random.choice([f for f, n in pool.items() if sum(n) == fewest])
        print(json.dumps({'finding': fid, 'file': f'findings/{fid}.json', 'existing_reviews': pool[fid][0],
                          'waiting_in_pull_requests': pool[fid][1]}, indent=1))
        return

    if mode not in AUDIT_OPTIONS:
        sys.exit(f'unknown option {mode}')
    count, busy, model = audit_options(sys.argv[2:])
    formula_units = [u for u in units if u['kind'] == 'formulas'] or units
    pool = [(key, None, u, extra) for key, _, u, extra in
            audit_pool(target, 1, formula_units, busy, family(model) if model else None)]
    show_units(choose_units(pool, count), count, False)


if __name__ == '__main__':
    main()
