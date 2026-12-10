"""Create an empty record with the fixed fields filled in, and print its path.

    python3 new.py <target-dir> finding  <unit-id> <finding-id>
    python3 new.py <target-dir> coverage <unit-id>
    python3 new.py <target-dir> review   <finding-id>
"""
import datetime
import json
import os
import re
import secrets
import sys

sys.dont_write_bytecode = True


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    target, kind = sys.argv[1].rstrip('/'), sys.argv[2]
    with open(os.path.join(target, 'snapshot', 'meta.json'), encoding='utf-8') as fh:
        sha = json.load(fh)['sha256'][:12]
    with open(os.path.join(target, 'units.json'), encoding='utf-8') as fh:
        units = {u['id'] for u in json.load(fh)}
    stamp = f'{datetime.date.today():%Y%m%d}-{secrets.token_hex(3)}'
    agent = {'model': '', 'harness': ''}
    if kind == 'finding':
        unit, fid = sys.argv[3], sys.argv[4]
        if unit not in units:
            sys.exit(f'unknown unit {unit!r}')
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', fid):
            sys.exit('finding id must be lower-case words joined by hyphens')
        path = os.path.join(target, 'findings', fid + '.json')
        rec = {'id': fid, 'snapshot': sha, 'unit': unit, 'category': '', 'cells': [], 'claim': '',
               'evidence': [], 'expected': '', 'proposed_fix': [], 'explanation': '',
               'impact': {'size': '', 'basis': ''}, 'confidence': '', 'agent': agent}
    elif kind == 'coverage':
        unit = sys.argv[3]
        if unit not in units:
            sys.exit(f'unknown unit {unit!r}')
        path = os.path.join(target, 'coverage', f'{unit}--{stamp}.json')
        rec = {'unit': unit, 'snapshot': sha, 'completed': False, 'checked': '', 'not_checked': '',
               'findings': [], 'leads_dismissed': [], 'handoffs': [], 'feedback': '', 'agent': agent}
    elif kind == 'review':
        fid = sys.argv[3]
        if not os.path.exists(os.path.join(target, 'findings', fid + '.json')):
            sys.exit(f'no finding {fid!r}')
        path = os.path.join(target, 'reviews', fid, f'{stamp}.json')
        rec = {'finding': fid, 'verdict': '', 'confidence': '', 'reasoning': '', 'impact_check': '', 'evidence': [],
               'agent': agent}
    else:
        sys.exit(__doc__)
    if os.path.exists(path):
        sys.exit(f'{path} already exists')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, indent=2)
        fh.write('\n')
    print(path)


if __name__ == '__main__':
    main()
