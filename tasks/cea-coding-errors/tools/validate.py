"""Check every finding, review and coverage record of a target against its snapshot.

    python3 validate.py <target-dir> [file ...]

With no files, checks everything under findings/, reviews/ and coverage/.
Exits non-zero if any record is malformed or quotes the spreadsheet wrongly.
"""
import glob
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recalc
import workbook
import xlsx

CATEGORIES = {'wrong-reference', 'inconsistent-formula', 'range-error', 'hardcoded-value',
              'unit-mismatch', 'label-mismatch', 'stale-value', 'sign-error', 'double-count',
              'transcription-error', 'source-error', 'logic-slip', 'other'}
SEVERITY = {'none', 'latent', 'small', 'moderate', 'large', 'unknown'}
CONFIDENCE = {'low', 'medium', 'high'}
VERDICTS = {'confirmed', 'refuted', 'unclear'}
ID = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*$')
TARGET = ''
SOURCES = {}


def need(rec, errors, field, kind, allowed=None, min_len=0):
    v = rec.get(field)
    if not isinstance(v, kind) or (isinstance(v, (str, list)) and len(v) < max(min_len, 1)):
        errors.append(f'"{field}" missing, empty or of the wrong type')
        return None
    if allowed and v not in allowed:
        errors.append(f'"{field}" is {v!r}; allowed: {", ".join(sorted(allowed))}')
    return v


def same_number(actual, quoted):
    """True if the quoted number is the stored one, written to at least six significant figures."""
    if math.isclose(actual, float(quoted), rel_tol=1e-9, abs_tol=1e-12):
        return True
    text = f'{float(quoted):.12g}'
    digits = len(text.replace('-', '').replace('.', '').lstrip('0').split('e')[0])
    return digits >= 6 and float(f'{actual:.{digits}g}') == float(quoted)


def is_stub(rec):
    """A record straight out of new.py, with nothing filled in yet."""
    fields = ('claim', 'explanation', 'checked', 'reasoning', 'verdict')
    return not any(rec.get(f) for f in fields)


def norm_formula(f):
    f = f.strip()
    if f.startswith('='):
        f = f[1:]
    return re.sub(r'\s+', '', f)


def check_evidence(items, tabs, errors):
    if not isinstance(items, list) or not items:
        errors.append('"evidence" must list at least one quoted cell')
        return
    for item in items:
        if not isinstance(item, dict) or 'cell' not in item:
            errors.append('each evidence item needs a "cell"')
            continue
        book = tabs
        if item.get('source'):
            folder = os.path.join(TARGET, 'sources', os.path.basename(str(item['source'])))
            if folder not in SOURCES:
                try:
                    SOURCES[folder] = workbook.load(folder)[1]
                except (OSError, ValueError):
                    SOURCES[folder] = None
            book = SOURCES[folder]
            if book is None:
                errors.append(f'evidence source {item["source"]!r}: no such folder under sources/')
                continue
        tab, ref = workbook.parse_address(str(item['cell']))
        if tab not in book:
            errors.append(f'evidence cell {item["cell"]!r}: no tab named {tab!r}')
            continue
        cell = book[tab].get(ref)
        if 'formula' not in item and 'value' not in item:
            errors.append(f'evidence for {item["cell"]} quotes neither "formula" nor "value"')
        if 'formula' in item:
            actual = cell['f'] if cell else None
            if actual is None:
                errors.append(f'{item["cell"]} holds no formula in the snapshot')
            elif norm_formula(str(item['formula'])) not in (norm_formula(actual), norm_formula(xlsx.logical(actual))):
                errors.append(f'{item["cell"]} formula is quoted as {item["formula"]!r} but the snapshot has ={actual}')
        if 'value' in item:
            actual = cell['v'] if cell else None
            quoted = item['value']
            if isinstance(actual, float) and isinstance(quoted, (int, float)) and not isinstance(quoted, bool):
                ok = same_number(actual, quoted)
            elif actual is None:
                ok = quoted in (None, '')
            else:
                ok = str(actual).strip() == str(quoted).strip()
            if not ok:
                errors.append(f'{item["cell"]} value is quoted as {quoted!r} but the snapshot has {actual!r}')


def check_agent(rec, errors):
    agent = rec.get('agent')
    if not isinstance(agent, dict) or not agent.get('model'):
        errors.append('"agent" must be an object with at least "model"')


def check_finding(path, rec, ctx):
    errors = []
    fid = need(rec, errors, 'id', str)
    if fid and (not ID.match(fid) or os.path.basename(path) != fid + '.json'):
        errors.append('"id" must be lower-case words joined by hyphens and equal the file name')
    if need(rec, errors, 'snapshot', str) and not ctx['sha'].startswith(rec['snapshot']) or len(str(rec.get('snapshot', ''))) < 12:
        errors.append(f'"snapshot" must be the first 12+ characters of {ctx["sha"][:12]}…')
    unit = need(rec, errors, 'unit', str)
    if unit and unit not in ctx['units']:
        errors.append(f'unknown unit {unit!r}')
    need(rec, errors, 'category', str, CATEGORIES)
    need(rec, errors, 'claim', str, min_len=20)
    need(rec, errors, 'expected', str, min_len=10)
    need(rec, errors, 'explanation', str, min_len=80)
    need(rec, errors, 'confidence', str, CONFIDENCE)
    cells = need(rec, errors, 'cells', list)
    for address in cells or []:
        tab, ref = workbook.parse_address(str(address).split(':')[0])
        if tab not in ctx['tabs']:
            errors.append(f'cell {address!r}: no tab named {tab!r}')
    check_evidence(rec.get('evidence'), ctx['tabs'], errors)
    impact = rec.get('impact')
    if not isinstance(impact, dict) or impact.get('size') not in SEVERITY or not impact.get('basis'):
        errors.append(f'"impact" needs "size" ({", ".join(sorted(SEVERITY))}) and "basis"')
    for fix in rec.get('proposed_fix') or []:
        if not isinstance(fix, dict) or 'cell' not in fix or ('formula' not in fix and 'value' not in fix):
            errors.append('each proposed_fix needs "cell" and either "formula" or "value"')
            continue
        tab, _ = workbook.parse_address(str(fix['cell']).split(':')[0])
        if tab not in ctx['tabs']:
            errors.append(f'proposed_fix cell {fix["cell"]!r}: no tab named {tab!r}')
        if 'formula' in fix:
            try:
                recalc.Parser(recalc.lex(str(fix['formula']).lstrip('='))).parse()
            except recalc.Unsupported as e:
                if not str(e).startswith('function'):
                    errors.append(f'proposed_fix formula {fix["formula"]!r} does not parse: {e}')
    check_agent(rec, errors)
    return errors


def check_review(path, rec, ctx):
    errors = []
    fid = need(rec, errors, 'finding', str)
    if fid:
        if fid not in ctx['findings']:
            errors.append(f'no finding with id {fid!r}')
        if os.path.basename(os.path.dirname(path)) != fid:
            errors.append('a review lives in reviews/<finding id>/')
    need(rec, errors, 'verdict', str, VERDICTS)
    need(rec, errors, 'reasoning', str, min_len=80)
    if rec.get('confidence') not in (None, '') and rec['confidence'] not in CONFIDENCE:
        errors.append(f'"confidence", if given, must be one of: {", ".join(sorted(CONFIDENCE))}')
    if 'evidence' in rec:
        check_evidence(rec['evidence'], ctx['tabs'], errors)
    check_agent(rec, errors)
    return errors


def check_coverage(path, rec, ctx):
    errors = []
    unit = need(rec, errors, 'unit', str)
    if unit and unit not in ctx['units']:
        errors.append(f'unknown unit {unit!r}')
    if unit and not os.path.basename(path).startswith(unit + '--'):
        errors.append('file name must start with "<unit id>--"')
    if not re.search(r'--[0-9]{8}-[0-9a-f]{6}\.json$', os.path.basename(path)):
        errors.append('file name must end with "--<YYYYMMDD>-<6 hex digits>.json"')
    if not ctx['sha'].startswith(str(rec.get('snapshot') or 'x')):
        errors.append('"snapshot" does not match this target')
    need(rec, errors, 'checked', str, min_len=80)
    if rec.get('completed') not in (True, False):
        errors.append('"completed" must be true or false')
    if rec.get('completed') is False and not rec.get('not_checked'):
        errors.append('"completed" is false, so "not_checked" must say where you stopped (or set "completed" to true)')
    for fid in rec.get('findings', []):
        if fid not in ctx['findings']:
            errors.append(f'lists finding {fid!r}, which does not exist')
    for item in rec.get('handoffs') or []:
        if not isinstance(item, dict) or not item.get('cells') or not item.get('note'):
            errors.append('each handoff needs "cells" and "note"')
    check_agent(rec, errors)
    return errors


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    global TARGET
    target = TARGET = sys.argv[1].rstrip('/')
    meta, tabs = workbook.load(target)
    with open(os.path.join(target, 'units.json'), encoding='utf-8') as fh:
        units = {u['id'] for u in json.load(fh)}
    ctx = {'sha': meta['sha256'], 'tabs': tabs, 'units': units,
           'findings': {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(target, 'findings', '*.json'))}}
    files = sys.argv[2:] or sorted(
        glob.glob(os.path.join(target, 'findings', '*.json')) +
        glob.glob(os.path.join(target, 'reviews', '*', '*.json')) +
        glob.glob(os.path.join(target, 'coverage', '*.json')))
    bad = 0
    for path in files:
        rel = os.path.relpath(os.path.abspath(path), os.path.abspath(target))
        top = rel.split(os.sep)[0]
        try:
            with open(path, encoding='utf-8') as fh:
                rec = json.load(fh)
            if not isinstance(rec, dict):
                raise ValueError('top level must be an object')
            if is_stub(rec) and len(sys.argv) == 2:
                print(f'skip {rel}  (unfinished: created by new.py and not yet filled in)')
                continue
        except (ValueError, OSError) as e:
            errors = [f'not readable as JSON: {e}']
        else:
            checker = {'findings': check_finding, 'reviews': check_review, 'coverage': check_coverage}.get(top)
            errors = checker(path, rec, ctx) if checker else ['not under findings/, reviews/ or coverage/']
        if errors:
            bad += 1
            print(f'FAIL {rel}')
            for e in errors:
                print(f'     - {e}')
        else:
            print(f'ok   {rel}')
    print(f'{len(files)} record(s) checked, {bad} failed')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
