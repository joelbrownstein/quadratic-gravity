"""Prepare or check a repo-local Valency Bond audit. Offline, Python 3.11+."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

if __package__:
    from .review import normalize, required
else:
    from review import normalize, required

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FILES = [HERE/'index.csv', HERE/'leads.csv', HERE/'audit-checks.csv', ROOT/'references.bib',
         HERE/'references.bib', HERE/'metadata.json']
STATES = {'done','partial','blocked','pending'}
VERDICTS = {'bibliography','manuscript','update','covered','defer','exclude','unresolved'}
LEVELS = {'record','abstract','text'}


def read_csv(file):
    with file.open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def title_id(value):
    text = unicodedata.normalize('NFKD',value.casefold())
    return ''.join(c for c in text if c.isalnum())


def identifier(value):
    kind = 'doi' if value.lower().startswith(('10.', 'doi:', 'https://doi.org/')) else 'arxiv'
    return normalize(kind,value)


def baseline():
    rows, leads, checks = [read_csv(p) for p in FILES[:3]]
    by_key = {r['key']:r for r in rows}
    ids, titles, groups = {}, {}, {}
    for r in rows:
        groups.setdefault((r['space'],r['topic']),[]).append(r['key'])
        titles.setdefault(title_id(r['title']),set()).add(r['key'])
        for kind in ('arxiv','doi'):
            if r[kind]:
                ident = normalize(kind,r[kind])
                if ids.setdefault(ident,r['key'])!=r['key']:
                    raise ValueError('Conflicting baseline ID '+ident)
    for edge in leads:
        key = edge['seed_key']
        ref = identifier(edge['seed_arxiv'])
        if key not in by_key or ids.setdefault(ref,key)!=key:
            raise ValueError('Unresolved seed '+key)
    work = {}
    for (space,topic),keys in groups.items():
        for task in ('foundations','recent'):
            work[f'{space} / {topic} / {task}'] = keys
    for space in dict.fromkeys(r['space'] for r in rows):
        seeds = [r['key'] for r in rows if r['space']==space]
        for task in ('forward citations','revisions','journal checks'):
            work[f'{space} / {task}'] = seeds
    for edge in leads:
        idx = identifier(edge['reported_citing_arxiv'])
        if idx not in ids:
            key = edge['seed_key']
            checks.append(dict(space=by_key[key]['space'],seed=key,identifier=idx,
                               reason='Earlier forward lead. Verify citing direction and relevance.'))
    for row in checks:
        if row['seed'] not in by_key:
            raise ValueError('Unknown checkpoint seed '+row['seed'])
        idx = identifier(row['identifier'])
        if idx not in ids:
            work[row['space']+' / check / '+idx] = [row['seed'],row['reason']]
    fingerprint = hashlib.sha256(b'\0'.join(f.read_bytes().replace(b'\r\n',b'\n') for f in FILES)).hexdigest()
    return fingerprint,work,ids,titles,by_key


def template(since, through):
    fingerprint,work,*_ = baseline()
    if date.fromisoformat(since)>date.fromisoformat(through):
        raise ValueError('Date window reversed')
    return dict(baseline=fingerprint,since=since,through=through,bond_coverage='',limitations='',
                tasks={key:dict(hints=hints,status='pending',queries=[],note='') for key,hints in work.items()},
                queries={},papers=[])


def check(data):
    fingerprint,work,ids,titles,by_key = baseline()
    if data['baseline']!=fingerprint:
        raise ValueError('Bibliography or checkpoints changed. Reconcile against the original audit commit.')
    if date.fromisoformat(data['since'])>date.fromisoformat(data['through']):
        raise ValueError('Date window reversed')
    required(data,'bond_coverage limitations')
    if set(data['tasks'])!=set(work):
        raise ValueError('Missing or unexpected tasks. Regenerate the template for comparison.')
    queries = data['queries']
    if not isinstance(queries,dict):
        raise ValueError('Expected query dictionary')
    for key,q in queries.items():
        required(q,'provider tool arguments outcome')
        if not re.fullmatch(r'[A-Za-z0-9_-]+',key):
            raise ValueError('Invalid query label')
        if q['status'] not in {'done','partial','blocked'}:
            raise ValueError('Bad query status '+key)

    def linked(row):
        qids = row['queries']
        if not isinstance(qids,list) or not qids or set(qids)-queries.keys():
            raise ValueError('Missing or unknown query reference')
        return [queries[i] for i in qids]

    gaps = []
    for label,t in data['tasks'].items():
        if t['status'] not in STATES or t['hints']!=work[label]:
            raise ValueError('Invalid status or altered seed list for '+label)
        if t['status']!='done':
            gaps.append(label)
        if t['status']=='pending':
            continue
        required(t,'note')
        evidence = linked(t)
        if t['status']=='done':
            if any(q['status']!='done' for q in evidence):
                raise ValueError('Incomplete query marked done for '+label)
            if label.endswith((' / recent',' / forward citations',' / revisions')) and not any(
                    q['provider']=='Bond' for q in evidence):
                raise ValueError('Bond evidence missing for '+label)
            if label.endswith(' / journal checks') and all(q['provider']=='Bond' for q in evidence):
                raise ValueError('Independent source missing for '+label)
    seen, flags = set(), []
    if not isinstance(data['papers'],list):
        raise ValueError('Expected paper list')
    for p in data['papers']:
        required(p,'space title seed recommendation reason evidence locator url')
        if not any(q['status']!='blocked' for q in linked(p)):
            raise ValueError('A failed lookup alone cannot verify a paper')
        if p['space'] not in {r['space'] for r in by_key.values()} or p['seed'] not in by_key:
            raise ValueError('Unknown space or seed')
        if p['recommendation'] not in VERDICTS or p['evidence'] not in LEVELS:
            raise ValueError('Unknown recommendation or evidence')
        source = urlsplit(p['url'])
        if source.scheme!='https' or not source.hostname:
            raise ValueError('Provide a public source URL')
        if p['recommendation']=='manuscript' and p['evidence']!='text':
            raise ValueError('A manuscript recommendation needs a primary text locator')
        item_ids = {normalize(k,p[k]) for k in ('doi','arxiv') if p.get(k)}
        item_ids.discard('')
        if not item_ids:
            raise ValueError('No identifier for '+p['title'])
        norm = title_id(p['title'])
        matched = {ids[i] for i in item_ids if i in ids}
        names = titles.get(norm,set())
        if len(matched)>1 or (matched and names and not matched.intersection(names)):
            raise ValueError('Conflicting matches for '+p['title'])
        tokens = item_ids | {'title:'+norm} | {'key:'+k for k in matched}
        if seen.intersection(tokens):
            raise ValueError('Combine duplicate reports for '+p['title'])
        seen.update(tokens)
        if matched and p['recommendation'] in {'bibliography','manuscript'}:
            raise ValueError('Already indexed. Use covered or update for '+str(matched))
        if p['recommendation'] in {'update','covered'} and not (matched or names):
            raise ValueError('No matching entry for '+p['title'])
        if names and not matched:
            gaps.append('Review title match for '+p['title'])
        flags.append((p['space'],p['recommendation'],','.join(sorted(matched or names)) or 'unmatched',p['title']))
    return gaps,flags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode',required=True)
    start = sub.add_parser('init')
    start.add_argument('file',type=Path)
    start.add_argument('--since',default='2026-11-01')
    start.add_argument('--through',default=date.today().isoformat())
    verify = sub.add_parser('check')
    verify.add_argument('file',type=Path)
    args = parser.parse_args()
    if args.mode=='init':
        data = template(args.since,args.through)
        with args.file.open('x',encoding='utf-8') as out:
            json.dump(data,out,ensure_ascii=False,indent=2)
            out.write('\n')
        print('Created',len(data['tasks']),'tasks for',args.since,'through',args.through)
        return
    data = json.loads(args.file.read_text(encoding='utf-8'))
    gaps, flags = check(data)
    print('Window',data['since'],'through',data['through'],'·',len(data['tasks']),'tasks')
    for f in flags:
        print(' · '.join(f))
    for label in gaps:
        print('OPEN',label)
    print(len(gaps),'open checks. This checks reporting and identity, not scientific completeness.')
    if gaps:
        raise SystemExit(2)


if __name__=='__main__':
    try:
        main()
    except (ValueError,TypeError,KeyError,OSError,AttributeError) as e:
        raise SystemExit('Audit input error: '+str(e))
