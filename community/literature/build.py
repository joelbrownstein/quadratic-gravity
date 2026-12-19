"""Build teaching pages from this repository's braced BibTeX dialect using Python 3.10+."""
import argparse
import csv
import io
import json
from pathlib import Path
import re
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
COMM = HERE.parent
ROOT = COMM.parent
REPO = 'https://github.com/joelbrownstein/quadratic-gravity/blob/'
SNAP = 'aa39aa6e865b92fb3e04544558a0e21237bf73bc'
MAPS = dict(L='LITERATURE_MAP.md', B='BLACK_HOLE_READING_LIST.md',
            H='HARTLE_COSMOLOGY_READING_LIST.md', A='AI_RESEARCH_MAP.md',
            V='community/literature/BIB-01-Review.md')
NAMES = dict(QG='Bibliography and reading paths', QGR='Renormalization bibliography',
             QGL='Computation and inference bibliography', QGB='Compact objects bibliography',
             QGC='Cosmology bibliography')
INTRO = dict(
    QGR='Bring two papers to the board. Express both actions in one field normalization, mark the scale varied in each and identify one quantity a second group could measure.',
    QGL='Choose a statistic before choosing an algorithm. On a fixed budget, would a smaller error bar survive an independent rerun including training time?',
    QGB='Trace a prediction from the interior conditions through exterior stability to a quantity in a waveform. Mark the first step where an extra model assumption enters.',
    QGC='Sketch three distinct questions on a time axis. Which state is prepared, which background evolves, and which perturbations reach the observer?')
LEVELS = dict(R='Record', A='Abstract', T='Text')
GUIDE = ('Record means a bibliographic starting point. Abstract and Text indicate checks reported in the linked project notes. '
         'Text can mean selected passages. Each question is a suggested exercise. A citation alone establishes no agreement.')


def read(p):
    return p.read_text(encoding='utf-8')


def clean(s):
    for old, new in [(r"\'n",'ń'),(r"\'a",'á'),(r'\~n','ñ'),(r'\v z','ž'),
                     (r'\phi^4','φ⁴'),(r'\Lambda','Λ'),('R^2','R²'),('--','–'),
                     (chr(96)*2,'“'),("''",'”')]:
        s = s.replace(old,new)
    return ' '.join(re.sub(r'[{}$]', '', s).split())


def bibtex(src):
    starts = list(re.finditer(r'^@\w+\{([^,]+),',src,re.M))
    records = {}
    for i, head in enumerate(starts):
        key = head[1].strip()
        if key in records:
            raise ValueError('Duplicate key '+key)
        chunk = src[head.end():starts[i+1].start() if i+1<len(starts) else None]
        fields = dict(line=src.count('\n',0,head.start())+1)
        for m in re.finditer(r'\b(author|title|doi|eprint|url|year|erratum)\s*=\s*\{',chunk,re.I):
            depth = 1
            for j in range(m.end(),len(chunk)):
                depth += (chunk[j]=='{') - (chunk[j]=='}')
                if not depth:
                    break
            if depth:
                raise ValueError('Unclosed field '+key)
            fields[m[1].lower()] = chunk[m.end():j].strip()
        author = fields['author']
        names = [p.split(',')[0] for p in author.split(' and ')]
        fields['by'] = clean(author if author.startswith('{') else
                             (names[0]+' et al.' if 'others' in names or len(names)>4 else ', '.join(names)))
        for field in ('title','author'):
            fields[field] = clean(fields[field])
        if not re.fullmatch(r'\d{4}', fields['year']):
            raise ValueError('Missing year '+key)
        records[key] = fields
    return records


def first_uses():
    uses = {}
    for stem in re.findall(r'^\\input\{(sections/[^}]+)\}', read(ROOT/'main.tex'),re.M):
        filename = stem+'.tex'
        tex = re.sub(r'(?<!\\)%[^\n]*','',read(ROOT/filename))
        for cite in re.finditer(r'\\cite\w*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}',tex):
            line = tex.count('\n',0,cite.start())+1
            for key in cite[1].split(','):
                uses.setdefault(key.strip(), f'{filename}#L{line}')
    return uses


def urls(rec):
    links = {}
    for field,label,base in [('doi','DOI','https://doi.org/'),('eprint','arXiv','https://arxiv.org/abs/'),
                             ('erratum','Erratum','https://doi.org/'),('url','Source','')]:
        if field in rec:
            url = base + quote(rec[field],safe=':/._-')
            if not url.startswith('https://'):
                raise ValueError(url)
            links[label] = url
    if not links:
        raise ValueError('No source for '+rec['title'])
    return links


def course_records(manuscript, extra, metadata):
    overlap = manuscript.keys() & extra.keys()
    if overlap:
        raise ValueError('Remove promoted readings from the course supplement '+str(overlap))
    records = {k:dict(v) for k,v in (manuscript | extra).items()}
    for key, edits in metadata.items():
        if key not in manuscript or edits.keys()-{'year','doi','eprint'}:
            raise ValueError('Unknown manuscript record or field '+key)
        for field, value in edits.items():
            if not value or (field=='year' and not re.fullmatch(r'\d{4}',value)):
                raise ValueError('Invalid bibliographic value '+key)
            if field!='year' and records[key].get(field):
                raise ValueError('Remove redundant course metadata for '+key)
            records[key][field] = value
    return records


def render():
    records = bibtex(read(ROOT/'references.bib'))
    uses = first_uses()
    if uses.keys()-records.keys():
        raise ValueError('Unknown citations '+str(uses.keys()-records.keys()))
    extra = bibtex(read(HERE/'references.bib'))
    records = course_records(records,extra,json.loads(read(HERE/'metadata.json')))
    spaces = json.loads(read(COMM/'spaces.json'))
    titles = {s:read(COMM/'pages'/(s+'.md')).splitlines()[0][2:].split(' | ')[-1]
              for _, *slugs in spaces.values() for s in slugs if not s.startswith('refs')}
    rows, seen = [], set()
    pages = {k:[] for k in NAMES}
    blob = REPO+read(HERE/'revision.txt').strip()+'/'
    for line in read(HERE/'guide.txt').splitlines():
        if not line:
            continue
        if line.startswith('# '):
            space, topic, lesson = line[2:].split(' | ')
            pages[space].extend(['','## '+topic,f'Companion lesson · [{titles[lesson]}]({lesson}.md)',''])
            continue
        key, evidence, question = line.split(' | ')
        if key in seen:
            raise ValueError('Duplicate guide row '+key)
        seen.add(key)
        rec = records[key]
        grade, *source = evidence.split()
        label = LEVELS[grade]
        if grade!='R' and not source:
            raise ValueError('Missing evidence '+key)
        note = ''
        if source:
            ref, = source
            name, num = MAPS[ref[0]],int(ref[1:])
            if num<1 or num>len(read(ROOT/name).splitlines()):
                raise ValueError('Invalid line '+ref)
            revision = REPO+'main/' if ref[0]=='V' else blob
            if ref[0]=='V' and f'[{key}]' not in read(ROOT/name).splitlines()[num-1]:
                raise ValueError('Review locator moved for '+key)
            note = f'{revision}{name}#L{num}'
        links = urls(rec)
        directory = REPO+'main/community/literature/' if key in extra else blob
        bib = f"{directory}references.bib#L{rec['line']}"
        first = blob+uses[key] if key in uses else ''
        meta = [f'[{key}]({bib})']+[f'[{k}]({v})' for k,v in links.items()]
        meta += [f'[First use]({first})' if first else 'Background reading',f'[{label}]({note})' if note else label]
        pages[space].extend([f"{rec['by']} ({rec['year']}) · {rec['title']}",question,' · '.join(meta),''])
        rows.append(dict(space=space,topic=topic,key=key,year=rec['year'],authors=rec['author'],
                         title=rec['title'],question=question,lesson=lesson,prior_check=label,project_note=note,
                         doi=rec.get('doi',''),arxiv=rec.get('eprint',''),source=next(iter(links.values())),
                         bibtex=bib,first_use=first))
    if records.keys()-seen:
        raise ValueError('Missing guide entries '+str(records.keys()-seen))
    index = [f'{len(rows)} readings · {len(uses)} cited in the manuscript · {len(rows)-len(uses)} for background. '
             'Choose a question, take it to the companion lesson and use First use to locate the argument in the manuscript.',
             '', '## Choose your reading group']
    for k,intro in INTRO.items():
        count = sum(r['space']==k for r in rows)
        index.append(f'- [{NAMES[k]}](refs{k.lower()}.md) · {count} papers. {intro}')
    index += ['', '## First meeting · Can a fourth vertex surprise us?',
              'Start with [Predict the fourth leg](identity.md). Ask one reader to fit the two- and three-point functions. '
              'Ask another to predict a reserved four-point projection. Before sharing the data, agree on the subtraction of exchange terms and identify what a change of scheme could move.',
              'Read Anderson et al. §§5–6 alongside Holdom on scale dependence in the [renormalization guide](refsqgr.md). '
              'Which step would need a new finite-volume matching calculation?',
              '', '## How to read the evidence',GUIDE,
              f'[BIB-01 review]({REPO}main/community/literature/BIB-01-Review.md) · Ten new readings and the remaining search gaps.',
              f'[Prior Valency Bond search log]({REPO}{SNAP}/BOND_SEARCH_LOG.md) · [Project literature map]({blob}LITERATURE_MAP.md)']
    outputs = {}
    for k,body in pages.items():
        slug = 'refs'+k.lower()
        if slug not in spaces[k] or not body:
            raise ValueError(k)
        lead = index if k=='QG' else [INTRO[k], '[All reading paths](refsqg.md) · '+GUIDE]
        outputs[COMM/'pages'/(slug+'.md')] = '\n'.join([f'# {k} | {NAMES[k]}',*lead,*body]).rstrip()+'\n'
    stream = io.StringIO()
    writer = csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    outputs[HERE/'index.csv'] = stream.getvalue()
    return outputs


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    for dest, body in render().items():
        if args.check:
            if not dest.exists() or read(dest)!=body:
                raise SystemExit('Rebuild '+str(dest))
        else:
            dest.write_text(body,encoding='utf-8')
    print('Bibliography checked' if args.check else 'Bibliography built')
