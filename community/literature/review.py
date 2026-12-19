"""Check a Claude handoff against the reading index. Read-only, offline, Python 3.11+."""
import csv
from datetime import date
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent


def required(row, keys):
    if not isinstance(row,dict):
        raise ValueError('Expected an object')
    for key in keys.split():
        if not isinstance(row.get(key),str) or not row[key].strip():
            raise ValueError('Missing text for '+key)


def normalize(kind, value):
    value = value.strip().lower()
    if not value:
        return ''
    if kind=='arxiv':
        value = re.sub(r'^arxiv:\s*|^https://arxiv.org/abs/', '', value)
        if not re.fullmatch(r'(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?',value):
            raise ValueError('Invalid arXiv ID '+value)
        return re.sub(r'v\d+$','',value)
    value = re.sub(r'^doi:\s*|^https://doi.org/', '',value)
    if not re.fullmatch(r'10\.\d{4,9}/\S+',value):
        raise ValueError('Invalid DOI '+value)
    return value


def review(data):
    required(data,'task date conclusion limitations')
    date.fromisoformat(data['date'])
    if not re.fullmatch('QG[RLBC]?-\\d{2}',data['task']):
        raise ValueError('Task name such as QGR-01 required')
    if not isinstance(data.get('queries'),list) or not data['queries']:
        raise ValueError('Supply the query log, including failed attempts')
    for q in data['queries']:
        required(q,'tool arguments outcome')
    if not isinstance(data.get('papers'),list):
        raise ValueError('Expected papers array')
    with (HERE/'index.csv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    keys = {row['key'] for row in rows}
    known = {(kind,normalize(kind,row[kind])):row['key'] for row in rows
             for kind in ('arxiv','doi') if row[kind]}
    # The manuscript's Liu entry is DOI-only. The search log also records its arXiv ID.
    with (HERE/'leads.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f):
            known['arxiv',r['seed_arxiv']] = r['seed_key']
    seen, output = set(), []
    for p in data['papers']:
        required(p,'title seed via evidence locator relation finding limitation url')
        if p['seed'] not in keys or p['via'] not in ('forward','search','seed','reference'):
            raise ValueError('Unknown seed or discovery method')
        if p['evidence'] not in ('record','abstract','text') or not p['url'].startswith('https://'):
            raise ValueError('Check evidence level and primary link')
        if p['relation'] not in ('unknown','context','supports','challenges','qualifies','method'):
            raise ValueError('Unrecognized relation')
        if p['evidence']!='text' and p['relation'] not in ('unknown','context'):
            raise ValueError('Inspect the text before classifying the scientific relation')
        ids = {(k,normalize(k,p[k])) for k in ('doi','arxiv') if p.get(k)}
        if not ids or ids & seen:
            raise ValueError('Missing or repeated identifier for '+p['title'])
        matches = {known[i] for i in ids if i in known}
        if len(matches)>1 or matches & seen:
            raise ValueError('Conflicting or repeated match '+str(matches))
        seen.update(ids | matches)
        output.append((next(iter(matches),'CHECK MANUALLY'),p['evidence'],p['title']))
    return output


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Usage: python3 review.py inbox/QGR-01.json')
    try:
        report = review(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))
    except (ValueError,TypeError,AttributeError,OSError,KeyError) as err:
        raise SystemExit('Check handoff: '+str(err))
    for row in report:
        print(' · '.join(row))
    print(len(report),'records checked for structure and identifier matches. Scientific review pending.')
