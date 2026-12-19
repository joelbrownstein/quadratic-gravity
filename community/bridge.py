"""Small Confluence Cloud v2 publisher. Python 3.11+, standard library."""
import argparse
from functools import lru_cache
import getpass
import netrc
import sys
import time
from urllib.error import URLError
from urllib.parse import urlsplit, parse_qs
import base64
import datetime
import hashlib
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler

ROOT = Path(__file__).resolve().parent
SITE = 'https://quadratic-gravity.atlassian.net/wiki'
SPACES = json.loads((ROOT / 'spaces.json').read_text())
INDEX = {slug: key for key, (_, *pages) in SPACES.items() for slug in pages}
if len(INDEX) != sum(len(x)-1 for x in SPACES.values()):
    raise ValueError('Duplicate page key')


def table(head, rows):
    def row(values, tag):
        return '<tr>' + ''.join(f'<{tag}>{escape(v)}</{tag}>' for v in values) + '</tr>'
    return '<table><tbody>' + row(head, 'th') + ''.join(row(r, 'td') for r in rows) + '</tbody></table>'


def roster(path):
    people = json.loads(Path(path).expanduser().read_text())
    seen, rows = set(), []
    if not isinstance(people, list):
        raise ValueError('Expected a list')
    for p in people:
        label = p['name'].strip().casefold()
        a, j = p['assigned'], p['joined']
        if (not label or label in seen or not isinstance(a, list) or not isinstance(j, list)
                or len(set(a+j)) != len(a+j) or set(a+j) - SPACES.keys()):
            raise ValueError('Duplicate name, missing name, invalid or repeated space')
        seen.add(label)
        date = datetime.date.fromisoformat(p['reviewed']).isoformat() if p['reviewed'] else 'Pending'
        rows.append([p['name'], p['role'], p['interests'], ', '.join(j) or '—',
                     ', '.join(a) or '—', date])
    return table(['Name', 'Role', 'Interests', 'Joined', 'Assigned at startup', 'Reviewed'], rows)


def inline(line, local):
    def link(m):
        label, url = m.groups()
        if url.endswith('.md') and '/' not in url:
            slug = url[:-3]
            key = INDEX[slug]
            if local:
                url = '#' + slug
            else:
                # Confluence resolves page titles within a space.
                return (f'<ac:link><ri:page ri:space-key="{key}" ri:content-title="{escape(title(slug))}" />'
                        f'<ac:plain-text-link-body><![CDATA[{label}]]></ac:plain-text-link-body></ac:link>')
        elif not url.startswith('https://'):
            raise ValueError('Invalid URL')
        return f'<a href="{escape(url)}">{escape(label)}</a>'
    out, pos = '', 0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)', line):
        out += escape(line[pos:m.start()]) + link(m)
        pos = m.end()
    return out + escape(line[pos:])


def source(slug):
    return (ROOT / 'pages' / (slug + '.md')).read_text().splitlines()


def title(slug):
    return source(slug)[0].removeprefix('# ')


def page_link(slug, label, local):
    if local:
        return f'<a href="#{escape(slug)}">{escape(label)}</a>'
    if slug.startswith('home'):
        dest = slug[4:]
        if dest not in HOMES:
            raise ValueError(dest)
        return f'<a href="{SITE}/spaces/{dest}/overview">{escape(label)}</a>'
    return inline(f'[{label}]({slug}.md)', False)


def teaching_page(slug):
    return INDEX[slug] != 'QGM' and not slug.startswith('refs')


def lesson_navigation(slug, local):
    key = INDEX[slug]
    links = [('home'+key, 'QG Commons Overview' if key=='QG' else key+' Overview'),
             ('refs'+key.lower(), key+' Bibliography')]
    if key!='QG':
        links.append(('homeQG','QG Commons'))
    elif slug!='commons':
        links.append(('commons','Full guide'))
    attrs = ' class="lesson-links"' if local else ''
    return f'<p{attrs}>'+' · '.join(page_link(dest,label,local) for dest,label in links)+'</p>'


def course_order(key):
    """Academic pages in the same order as the reader and the Confluence space guide."""
    return [slug for slug in SPACES[key][1:] if teaching_page(slug)]


def lesson_label(slug):
    return title(slug).split(' | ')[-1]


def course_footer(slug, local):
    key = INDEX[slug]
    order = course_order(key)
    pos = order.index(slug)
    def step(dest, direction):
        name = lesson_label(dest)
        return page_link(dest, direction+' · '+name, local)
    actions = []
    if pos:
        actions.append(step(order[pos-1],'← Previous'))
    if pos+1 < len(order):
        actions.append(step(order[pos+1],'Next →'))
    elif pos:
        actions.append(page_link(order[0],'Restart course ↺',local))
    progress = f'{key} · Lesson {pos+1} of {len(order)}'
    if local:
        return (f'<div class="course-steps"><strong>{progress}</strong>'
                +''.join(actions)+'</div>')
    return f'<hr /><p><strong>{progress}</strong></p><p>'+' &#160; · &#160; '.join(actions)+'</p>'


def render(slug, members=None, local=False, *, legacy=False, steps=True):
    out, listing, code = [], False, False
    for line in source(slug)[1:] + ['']:
        if listing and not line.startswith('- '):
            out.append('</ul>')
            listing = False
        if line == '```':
            out.append('</pre>' if code else '<pre>')
            code = not code
        elif code:
            out.append(escape(line) + '\n')
        elif line.startswith('- '):
            if not listing:
                out.append('<ul>')
            listing = True
            out.append('<li>' + inline(line[2:], local) + '</li>')
        elif line == '{{members}}':
            out.append(roster(members) if members else table(['Name','Role','Interests','Joined','Assigned at startup','Reviewed'],[['Private register','—','—','—','—','Pending']]))
        elif line == '{{directory}}':
            out.append(table(['Key','Working group'], [[k,v[0]] for k,v in SPACES.items()]))
        elif line and line.split(' · ',1)[0] in {'Validation','Requirements','Source','Open question'} and ' · ' in line:
            label,rest = line.split(' · ',1)
            out.append('<p><strong>'+label+'</strong> · '+inline(rest,local)+'</p>')
        elif slug.startswith('refs') and re.match(r'^.+ \(\d{4}\) · ',line):
            out.append('<p><strong>'+inline(line,local)+'</strong></p>')
        elif line == 'Expected output':
            out.append('<p><strong>Expected output</strong></p>')
        elif line:
            tag = 'h2' if line.startswith('## ') else 'p'
            out.append(f'<{tag}>' + inline(line.removeprefix('## '), local) + f'</{tag}>')
    if code:
        raise ValueError('Unclosed code block')
    if not local:
        root = SPACES[INDEX[slug]][1]
        trail = ['[Commons](commons.md)'] if slug != 'commons' else []
        if root != slug and root != 'commons':
            trail.append(f'[{INDEX[slug]} overview]({root}.md)')
        if trail and (legacy or not teaching_page(slug)):
            out.insert(0, '<p>'+inline(' · '.join(trail),False)+'</p>')
        if slug == root:
            children = [s for s in SPACES[INDEX[slug]][2:]]
            out.append('<h2>In this space</h2><ul>'+''.join(
                '<li>'+inline(f'[{title(s)}]({s}.md)',False)+'</li>' for s in children)+'</ul>')
    if teaching_page(slug) and not legacy:
        links = lesson_navigation(slug, local)
        if steps:
            out.append(course_footer(slug,local))
        out = [links, *out, links]
    return ''.join(out)


HOMES = json.loads((ROOT / 'overviews.json').read_text(encoding='utf-8'))


SITE_CONTENT = json.loads((ROOT / 'site.json').read_text(encoding='utf-8'))


def site_home(local=False, targets=None):
    """QQG is the site entrance. It has no course or roster of its own."""
    spec = SITE_CONTENT

    def link(slug, label):
        if targets is not None:
            targets.add(slug)
        return page_link(slug, label, local)

    def paragraph(body, style=''):
        attr = f' class="{style}"' if style and local else ''
        return f'<p{attr}>{body}</p>'

    courses = spec['courses']
    if set(courses) != {k for k in SPACES if course_order(k)}:
        raise ValueError('Match the QQG course directory to the academic spaces.')
    lessons = sum(len(course_order(k)) for k in courses)
    papers = {k:sum('references.bib#L' in line for line in source('refs'+k.lower())) for k in courses}
    heading = 'h1' if local else 'h2'
    out = ['<div class="site-intro">' if local else '',
           paragraph('<strong>QQG &#160; / &#160; Research and teaching</strong>', 'eyebrow'),
           f'<{heading}>{escape(spec["title"])}</{heading}>',
           paragraph(escape(spec['intro']), 'lead'),
           paragraph('<strong>'+link('commons','Start with the Commons')+'</strong> &#160; · &#160; '+
                     link('homeBIB','Browse the bibliography')+' &#160; · &#160; '+
                     link('questions','Ask a scientist'), 'actions'),
           paragraph(f'{len(courses)} courses · {lessons} lessons · {len(lesson_slugs())} reproducible calculations · '
                     f'{sum(papers.values())} readings','site-counts'),
           '</div>' if local else '',
           '<h2>Choose a course</h2>',
           paragraph('Open a space for its numbered contents, or try a single problem. '
                     'Use Previous and Next to follow the course in order. The final lesson links back to the beginning.'),
           '<table><tbody>']
    for key,(name, question, example, action) in courses.items():
        order = course_order(key)
        if example not in order:
            raise ValueError('Check the example lesson for '+key)
        left = ('<strong>'+link('home'+key, key+' · '+name)+'</strong><br />'
                +str(len(order))+' lessons · '+link('refs'+key.lower(),f'{papers[key]} readings'))
        right = (escape(question)+'<br />'+link(order[0],'Lesson 1')+' &#160; · &#160; '+link(example,action))
        out.append('<tr><th scope="row"><p>'+left+'</p></th><td><p>'+right+'</p></td></tr>')
    out.extend(['</tbody></table>','<h2>Seminar · How would you measure a running coupling?</h2>',
                paragraph('Bring a sheet of paper and a sign prediction. Work through these three questions with a partner, '
                          'or follow the '+link('course','six-meeting graduate seminar')+'.'),'<ol>'])
    for slug,label,task in spec['seminar']:
        out.append('<li><p><strong>'+link(slug,label)+'</strong> · '+escape(task)+'</p></li>')
    repo = spec['repository']
    if not repo.startswith('https://github.com/'):
        raise ValueError('Expected a GitHub project URL')
    out.extend(['</ol>','<h2>Reproduce a calculation</h2>',
                paragraph('Open the '+link('lattice','lattice lab')+' and find <strong>Reproduce this calculation</strong>. '
                          'Use the linked source revision, check the requirements and run the command from the repository root. '
                          'Compare your result with the expected output before changing any parameters.'),
                '<blockquote>'+paragraph('<strong>First check</strong> · On the 4⁴ grid, look for a passing status and 32 checked directions. '
                                         'If the check fails, record the revision, Python version and first discrepancy.')+'</blockquote>',
                '<h2>From a paper to a research question</h2>',
                paragraph('Choose a field in '+link('homeBIB','BIB')+' and follow a paper’s DOI or arXiv link. '
                          'Use <strong>First use</strong> to see where the manuscript cites it. '
                          'Record, Abstract and Text show the extent of prior review. Text may cover only selected passages.'),
                paragraph((link('refsqg','Search the reading index')+' by author, topic, DOI or arXiv identifier.' if local else
                           'To find a citation, search Confluence for a BibTeX key such as <strong>Anderson:2026</strong> '
                           'or open the '+link('refsqgr','renormalization guide')+' and search within the page.')),
                paragraph(escape(spec['research'])),
                paragraph(link('paper','Paper I study design')+' · '+link('identity','The four-point test')+' · '+
                          f'<a href="{escape(repo)}/blob/main/main.tex">Manuscript source</a> · '+
                          f'<a href="{escape(repo)}">GitHub repository</a>', 'wayfinding'),
                '<h2>Take part</h2>',
                paragraph('Joel Brownstein welcomes questions at any stage. Comment on a lesson or use the '+
                          link('questions','question notebook')+' to share an equation, what you tried and where you got stuck. '
                          'If you are organizing a discussion, ask a colleague to check one assumption independently.'),
                paragraph('For membership or access, contact a space steward. '+
                          link('homeQGM','QGM · Community management')+' is for authorized stewards. '
                          'Keep personal details and membership changes out of public comments.'),
                paragraph(link('homeQG','QG Commons')+' · '+link('homeBIB','Bibliography')+' · '+
                          link('course','Seminar syllabus'), 'wayfinding')])
    return ''.join(out)


def overview(key, local=False, targets=None):
    """Render one homepage using native Confluence links or local reader anchors."""
    if key == 'QQG':
        return site_home(local,targets)
    spec = HOMES[key]
    def link(slug, label):
        if targets is not None:
            targets.add(slug)
        return page_link(slug,label,local)

    def count(slug):
        return sum('references.bib#L' in line for line in source(slug))

    def para(content, style):
        attr = f' class="{style}"' if local else ''
        return f'<p{attr}>{content}</p>'

    bib = key == 'BIB'
    name = spec['name']
    top = [link('homeQG', 'Commons')] if key != 'QG' else []
    if not bib:
        top.append(link('homeBIB', 'Bibliography index'))
    if key in SPACES:
        top.append(link(SPACES[key][1], 'Stewardship desk' if key=='QGM' else 'Full guide'))
    heading = 'h1' if local else 'h2'
    page = [para(f'<strong>{key} &#160; / &#160; {escape(name)}</strong>', 'eyebrow'),
            f'<{heading}>{escape(spec["headline"])}</{heading}>',para(escape(spec['intro']),'lead')]
    if bib:
        total = sum(count(r[0]) for r in spec['rows'])
        page.append(para(f'<strong>{total} readings</strong> · {len(spec["rows"])} guides · '+link('homeQG','Visit the Commons'),'actions'))
    else:
        course = course_order(key)
        entries = course or SPACES[key][1:]
        if course:
            guide = 'refs'+key.lower()
            page.append(para('<strong>'+link(course[0],'Start lesson 1')+'</strong> &#160; · &#160; '+
                             link(guide, f'{key} bibliography · {count(guide)} papers'), 'actions'))
        section = f'{len(course)} lessons' if course else 'Stewardship'
        page.append('<h2>Table of contents · '+section+'</h2>')
        page.append('<ol class="contents">' if local else '<ol>')
        for slug in entries:
            page.append('<li><p>'+link(slug,lesson_label(slug))+'</p></li>')
        page.append('</ol>')
    heading = 'Table of contents · '+spec['section'] if bib else spec['section']
    page.append('<h2>'+escape(heading)+'</h2>')
    if not bib:
        page.append(para(link(*spec['primary'])+' &#160; · &#160; '+
                         link(*spec['secondary']), 'reading'))
    page.append('<table><tbody>')
    for number,(dest, label, detail) in enumerate(spec['rows'],1):
        if bib:
            k = INDEX[dest]
            first = f'<strong>{number}. {link(dest, k+" · "+label)}</strong><br />{count(dest)} papers'
            second = escape(detail)+'<br />'+link('home'+k, k+' overview')
        else:
            first = '<strong>'+link(dest,label)+'</strong>'
            second = escape(detail)
        page.append(f'<tr><th scope="row"><p>{first}</p></th><td><p>{second}</p></td></tr>')
    page.append('</tbody></table>')
    if 'note' in spec:
        page.append(para(escape(spec['note']),'note'))
    dest, section, label, detail = spec['feature']
    page.append('<h2>'+escape(section)+'</h2>')
    page.append('<blockquote><p><strong>'+link(dest,label)+'</strong></p><p>'+escape(detail)+'</p></blockquote>')
    if 'extra' in spec:
        top.append(link(*spec['extra']))
    if not bib:
        page.append(para(' · '.join(top),'wayfinding'))
    elif local:
        page.append(para(link('refsqg','Search all papers by author, topic or identifier'),'wayfinding'))
    return ''.join(page)


def get_space(key):
    space = lookup('spaces',keys=key)
    if not space or space.get('key')!=key or space.get('status')!='current' or not space.get('homepageId'):
        raise RuntimeError(f'{key} needs a visible, current space and an assigned Overview page')
    return space


def read_home(key,space):
    page_id = str(space['homepageId'])
    doc = api('GET','pages/'+page_id,**{'body-format':'storage'})
    if (str(doc.get('id'))!=page_id or str(doc.get('spaceId'))!=str(space['id'])
            or doc.get('status')!='current' or not doc.get('title')
            or not isinstance(doc.get('body',{}).get('storage',{}).get('value'),str)):
        raise RuntimeError('Cannot verify the current homepage for '+key)
    return doc


def home_action(key,doc,body):
    old = doc['body']['storage']['value']
    revision = doc['version']['number']
    tag = 'qg-home/'+key+'/'+hashlib.sha256(body.encode()).hexdigest()[:24]
    if 'qg-v1/' in old:
        raise RuntimeError(key+' uses a managed course page as its home. Assign a separate space homepage first.')
    if 'qg-home/' not in old:
        return 'REPLACE', tag
    marks = re.findall(r'qg-home/[A-Z]+/[a-f0-9]{24}/[0-9]+',old)
    if len(marks)!=1 or not re.fullmatch(f'qg-home/{key}/[a-f0-9]{{24}}/{revision}',marks[0]):
        raise RuntimeError('Homepage edited outside this publisher. Review '+key+' in Confluence before proceeding.')
    return ('SKIP' if marks[0]==tag+'/'+str(revision) else 'UPDATE'), tag


def home_plan(selected=None):
    keys = list(dict.fromkeys(selected or HOMES))
    jobs, targets, spaces = [], set(), {}
    for k in keys:
        space = spaces[k] = get_space(k)
        doc = read_home(k,space)
        body = overview(k,targets=targets)
        action,tag = home_action(k,doc,body)
        print(action,k,repr(doc['title']),f"page={doc['id']} version={doc['version']['number']}",
              f'{SITE}/spaces/{k}/overview')
        jobs.append((action,k,doc,body,tag))
    for k in sorted({s[4:] if s.startswith('home') else INDEX[s] for s in targets}-spaces.keys()):
        spaces[k] = get_space(k)
    missing, guides = [], []
    for slug in sorted(targets):
        if slug.startswith('home'):
            continue
        k = INDEX[slug]
        space = spaces[k]
        def find_page(s):
            row = lookup('pages',**{'space-id':space['id'],'title':title(s),'status':'current'})
            if row and (row.get('title')!=title(s) or str(row.get('spaceId'))!=str(space['id'])
                        or str(row['id'])==str(space['homepageId']) or row.get('status')!='current'):
                raise RuntimeError('Check conflicting destination '+title(s))
            return row
        if find_page(slug):
            continue
        if slug.startswith('refs') and k in keys:
            parent = find_page(SPACES[k][1])
            if parent:
                guides.append((k,slug,space['id'],parent['id']))
                print('CREATE',k,title(slug),'under',parent['id'])
                continue
        missing.append(k+' / '+title(slug))
    if missing:
        raise RuntimeError('Missing or inaccessible links. Check permissions and publish missing course pages first. '
                           'For missing bibliographies run bibliography. '+', '.join(missing))
    print('Checked',len(targets),'destinations. Planned',sum(j[0]!='SKIP' for j in jobs),
          'homepage replacements or updates and',len(guides),'new reading guides.')
    return jobs,guides


def snapshot_homes(jobs,root):
    # Homepage bodies may include private material. Keep them outside the repository.
    directory = root/datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    directory.mkdir(mode=0o700,parents=True,exist_ok=False)
    for action,k,doc,_,_ in jobs:
        if action=='SKIP':
            continue
        fields = {name:doc[name] for name in ['id','spaceId','title','version','body']}
        with os.fdopen(os.open(directory/(k+'.json'),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w',encoding='utf-8') as f:
            json.dump(fields,f,ensure_ascii=False,indent=2)
    print('Private copies of published homepage bodies saved in',directory)
    return directory


def same_home(doc):
    return (doc['id'],doc['spaceId'],doc['version']['number'],doc['title'],doc['body']['storage']['value'])


def update_homes(selected=None,plan_only=False,backup_root=None):
    jobs,guides = home_plan(selected)
    todo = [j for j in jobs if j[0]!='SKIP']
    if plan_only or not (todo or guides):
        return
    print('REPLACE overwrites the entire current Overview body. Finish or save outstanding drafts first.')
    print('Page IDs and titles stay in place. Only the listed pages will be written.')
    if input('Type PUBLISH to continue, or Enter to stop: ').strip()!='PUBLISH':
        return
    # Revalidate the complete write set before any write, then use optimistic version checks.
    latest, additions = home_plan(selected)
    if ([(a,k,same_home(d),t) for a,k,d,_,t in jobs]!=[(a,k,same_home(d),t) for a,k,d,_,t in latest]
            or guides!=additions):
        raise RuntimeError('The plan changed during review. Run overviews-plan again.')
    if todo:
        snapshot_homes(todo,backup_root or Path.home()/'.qg-overview-backups')
    for k,slug,space_id,parent in guides:
        body = render(slug)
        stamp = 'qg-v1/'+slug+'/'+hashlib.sha256(body.encode()).hexdigest()[:24]
        body += f'<p><sub>QG Commons · {stamp}/1</sub></p>'
        created = api('POST','pages',dict(spaceId=space_id,parentId=parent,title=title(slug),status='current',
                                          body=dict(representation='storage',value=body)))
        print('Created',k,title(slug),created['id'])
    for _,k,doc,body,tag in todo:
        if same_home(read_home(k,get_space(k)))!=same_home(doc):
            raise RuntimeError('Overview changed before writing '+k)
        ver = doc['version']['number']+1
        body += f'<p><sub>QG Commons · {tag}/{ver}</sub></p>'
        payload = dict(id=doc['id'],spaceId=doc['spaceId'],title=doc['title'],status='current',
                       version=dict(number=ver,message='Refresh '+k+' space overview'),
                       body=dict(representation='storage',value=body))
        api('PUT','pages/'+str(doc['id']),payload)
        print('Saved',SITE+'/spaces/'+k+'/overview')
    final, remaining = home_plan(selected)
    if remaining or any(job[0]!='SKIP' for job in final):
        raise RuntimeError('Verification incomplete. Check overviews-plan before retrying.')
    print('Verified',len(final),'space homepages.')


def preview(path, members):
    nav, pages = [], []
    nav.append('<div class="directory"><a href="#homeQQG"><b>QQG</b> Site home</a><b>Space overviews</b>')
    pages.append(f'<article class="landing" id="homeQQG">{site_home(True)}</article>')
    for key,spec in HOMES.items():
        label = dict(QG='Commons',QGR='Renormalization',QGL='Scientific computing',QGB='Compact objects',
                     QGC='Cosmology',QGM='Stewardship',BIB='Bibliography')[key]
        nav.append(f'<a href="#home{key}"><b>{key}</b> {label}</a>')
        pages.append(f'<article class="landing" id="home{key}">{overview(key,True)}</article>')
    nav.append('</div>')
    for key, (name, *slugs) in SPACES.items():
        nav.append(f'<details><summary><b>{key}</b> &nbsp; {escape(name)}</summary>')
        for i, slug in enumerate(slugs):
            heading = escape(title(slug))
            label = heading.split(' | ')[-1] if i else 'Full guide'
            nav.append(f'<a href="#{slug}">{label}</a>')
            caption = f'{key} / {escape(name)}'
            if teaching_page(slug):
                position = f'Lesson {i+1} of {len(course_order(key))}'
                foot = f'<footer><a href="#{slug}">↑ Back to top</a></footer>'
            else:
                caption = f'<a href="#home{key}">{caption}</a>'
                position = 'Bibliography' if slug.startswith('refs') else f'{i+1:02} / {len(slugs):02}'
                onward = (f'<a href="#{slugs[i+1]}">Next · {escape(title(slugs[i+1]).split(" | ")[-1])} →</a>'
                          if i+1<len(slugs) else '<a href="#homeQG">Back to Commons</a>')
                foot = f'<footer><a href="#home{key}">↑ {key} overview</a>{onward}</footer>'
            pages.append(f'<article id="{slug}"><small>{caption} &#160; · &#160; {position}</small>'
                         f'<h1>{heading}</h1>{render(slug,members,True)}{foot}</article>')
        nav.append('</details>')
    html = (ROOT/'reader.html').read_text().replace('<!--NAV-->', ''.join(nav)).replace('<!--PAGES-->', ''.join(pages))
    Path(path).write_text(html,encoding='utf-8')


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


@lru_cache
def endpoint(scoped):
    if not scoped:
        return SITE
    # Discover the ID only at the fixed tenant, without forwarding credentials.
    with build_opener(Direct).open(SITE.removesuffix('/wiki')+'/_edge/tenant_info',timeout=20) as r:
        cloud = json.load(r)['cloudId']
    if not re.fullmatch(r'[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}',cloud):
        raise ValueError('Unexpected cloud ID')
    return 'https://api.atlassian.com/ex/confluence/'+cloud+'/wiki'


def api(method, route, data=None, **query):
    email, token, scoped = credentials()
    url = endpoint(scoped) + '/api/v2/' + route + ('?' + urlencode(query) if query else '')
    auth = email + ':' + token
    req = Request(url, method=method, data=json.dumps(data).encode() if data else None,
                  headers={'Authorization':'Basic '+base64.b64encode(auth.encode()).decode(),
                           'Accept':'application/json','Content-Type':'application/json'})
    for attempt in range(3):
        try:
            with build_opener(Direct).open(req, timeout=35) as resp:
                return json.load(resp)
        except HTTPError as e:
            if e.code == 429 and method == 'GET' and attempt < 2:
                delay = e.headers.get('Retry-After','3')
                if delay.isdigit() and int(delay)<=60:
                    time.sleep(int(delay))
                    continue
            hints = {401:'Verify account, token and token type.',403:'Check scopes and space permissions.',
                     409:'Concurrent edit. Re-run the plan.',429:'Wait for the rate limit, then re-plan.'}
            hint = hints.get(e.code,'Check site configuration, keys and permissions.')
            if route == 'spaces' and method == 'POST':
                hint += ' If space creation is unavailable, create missing keys in Confluence.'
            raise RuntimeError(f'{method} {route} HTTP {e.code}. {hint}') from None


def lookup(route, **filters):
    result = api('GET', route, **filters)
    rows = result['results']
    if len(rows) > 1 or result.get('_links',{}).get('next'):
        raise ValueError('Ambiguous lookup')
    return rows[0] if rows else None


def inventory():
    found, cursor, seen = {}, {}, set()
    while True:
        data = api('GET','spaces',limit=100,**cursor)
        for space in data['results']:
            if space['key'] in SPACES:
                found[space['key']] = space
        nxt = data.get('_links',{}).get('next')
        if not nxt:
            break
        # Never follow a remote URL with the Authorization header.
        token = parse_qs(urlsplit(nxt).query).get('cursor',[None])[0]
        if not token or token in seen:
            raise RuntimeError('Incomplete space inventory')
        seen.add(token)
        cursor = {'cursor':token}
    for key,(name,*_) in SPACES.items():
        row = found.get(key)
        if row:
            print(f"{key:4}  {row['name']}  id={row['id']}  {SITE}/spaces/{key}")
        else:
            print(f'{key:4}  Not visible or missing · {name}')
    return found


def lesson_slugs():
    return {s for s,k in INDEX.items() if k != 'QGM' and
            '## Reproduce this calculation' in source(s)}


def bibliography_slugs():
    return {s for s,k in INDEX.items() if k != 'QGM' and
            (s == SPACES[k][1] or s == 'refs'+k.lower())}


def page_stamp(slug,body):
    return 'qg-v1/' + slug + '/' + hashlib.sha256(body.encode()).hexdigest()[:24]


def sync(mode, members=None, selected=None, approved=None, lessons=False, bibliography=False, navigation=False):
    if sum((lessons,bibliography,navigation))>1:
        raise ValueError('Choose one scope')
    if navigation:
        targets = {s for s in INDEX if teaching_page(s)}
    elif bibliography:
        targets = bibliography_slugs()
    else:
        targets = lesson_slugs() if lessons else set(INDEX)
    bodies = {s:render(s,members) for s in targets if not selected or INDEX[s] in selected}
    if not bodies:
        raise ValueError('No matching pages in selected spaces')
    spaces, jobs, conflicts = {}, [], []
    for k, (name,*pages) in SPACES.items():
        if not any(slug in bodies for slug in pages):
            continue
        space = lookup('spaces', keys=k)
        if not space:
            print('MISSING', k, name)
            if mode == 'provision':
                api('POST','spaces',{'name':name,'key':k})
            else:
                conflicts.append(k)
            continue
        if space['key'] != k or space.get('status','current') != 'current':
            raise ValueError('Check space key and status')
        print('SPACE', k, space.get('name',name), 'ID', space['id'])
        spaces[k] = space
        if mode == 'provision':
            continue
        if navigation:
            bib = title('refs'+k.lower())
            guide = lookup('pages',**{'space-id':space['id'],'title':bib,'status':'current'})
            if (not space.get('homepageId') or not guide or guide.get('title')!=bib
                    or guide.get('spaceId')!=space['id'] or guide.get('id')==space['homepageId']):
                raise RuntimeError(f'Check {k} Overview and {bib}. Run bibliography first if the guide is missing.')
        for slug in pages:
            if slug not in bodies:
                continue
            old = lookup('pages', **{'space-id':space['id'],'title':title(slug),'status':'current'})
            if slug == 'roster' and old and not members:
                print('PRESERVE existing roster · no private input')
                continue
            stamp = page_stamp(slug,bodies[slug])
            if navigation and (not old or str(old['id'])==str(space['homepageId'])):
                raise RuntimeError('Expected a separate, existing lesson for '+title(slug))
            op = 'CREATE'
            if old:
                old = api('GET','pages/'+str(old['id']), **{'body-format':'storage'})
                markers = re.findall(r'qg-v1/[a-z]+/[0-9a-f]{24}/[0-9]+', old['body']['storage']['value'])
                msg = markers[0] if len(markers) == 1 else ''
                revision = '/' + str(old['version']['number'])
                if (old['title'] != title(slug) or old['spaceId'] != space['id']
                        or not re.fullmatch('qg-v1/'+slug+'/[0-9a-f]{24}'+revision, msg)):
                    op = 'CONFLICT'
                    conflicts.append(slug)
                else:
                    op = 'SKIP' if msg == stamp + revision else 'UPDATE'
                    if navigation and op=='UPDATE':
                        # Accept the published bodies from v5 (links) and v4 (original trail).
                        prior = [render(slug,steps=False),render(slug,legacy=True)]
                        if msg not in {page_stamp(slug,body)+revision for body in prior}:
                            raise RuntimeError('Lesson differs from the expected prior versions. Review '+title(slug))
            print(op, k, title(slug))
            jobs.append((op,k,slug,old,stamp))
    # The QG seminar sits under the Commons, whose body is outside lesson updates.
    parents = {}
    for op,k,slug,_,_ in jobs:
        root = SPACES[k][1]
        if op=='CREATE' and root not in bodies and root not in parents:
            parent = lookup('pages',**{'space-id':spaces[k]['id'],'title':title(root),'status':'current'})
            if parent is None:
                conflicts.append(title(root))
            else:
                parents[root] = parent['id']
    if conflicts:
        raise RuntimeError('Resolve before publication: '+', '.join(conflicts))
    if mode != 'apply':
        return jobs
    def signature(plan):
        return [(op,k,slug,old['id'] if old else None,old['version']['number'] if old else None,stamp)
                for op,k,slug,old,stamp in plan]
    if approved is not None and signature(approved) != signature(jobs):
        raise RuntimeError('The remote or source changed since review. Please make a fresh plan.')
    ids = dict(parents)
    for op,k,slug,old,stamp in jobs:
        if op == 'SKIP':
            ids[slug] = old['id']
            continue
        space = spaces[k]
        root = SPACES[k][1]
        version = old['version']['number']+1 if old else 1
        footer = f'<p><sub>QG Commons · {stamp}/{version}</sub></p>'
        payload = dict(title=title(slug), status='current', spaceId=space['id'],
                       body=dict(representation='storage',value=bodies[slug]+footer))
        if old:
            payload['version'] = dict(number=version, message='Sync research guide')
            payload['id'] = old['id']
            saved = api('PUT','pages/'+str(old['id']),payload)
        else:
            parent = space.get('homepageId') if root == slug else ids[root]
            if parent:
                payload['parentId'] = parent
            saved = api('POST','pages',payload)
        ids[slug] = saved['id']
        print('Saved', SITE+'/spaces/'+k+'/pages/'+str(saved['id']))
    return jobs



def verify(members=None, selected=None, lessons=False, bibliography=False, navigation=False):
    jobs = sync('plan',members,selected,lessons=lessons,bibliography=bibliography,navigation=navigation)
    if any(op != 'SKIP' for op,*_ in jobs):
        raise RuntimeError('Remote differences remain. Review the plan before reapplying.')
    print('Verified',len(jobs),'page revisions. No updates pending.')
    for _,k,slug,remote,_ in jobs:
        if SPACES[k][1] == slug:
            print(k,SITE+'/spaces/'+k+'/pages/'+str(remote['id']))


def tenant_login():
    """Look up only the exact tenant. Never use a default or another site's login."""
    host = urlsplit(SITE).hostname
    try:
        # Passing no filename enables the standard library's POSIX security checks.
        entry = netrc.netrc().hosts.get(host)
    except FileNotFoundError:
        return None
    except (netrc.NetrcParseError, OSError, UnicodeError):
        # Parser error messages may contain a token taken from a malformed file.
        raise RuntimeError('Cannot read ~/.netrc safely. Check its syntax and ownership, '
                           'then run chmod 600 ~/.netrc on macOS.') from None
    if entry is None:
        return None
    login, _, password = entry
    if not login or login == 'anonymous' or not password:
        raise RuntimeError(f'Check the login and password fields for {host} in ~/.netrc.')
    return login, password


@lru_cache(maxsize=1)
def credentials():
    """Keep credentials in this process. Complete environment pairs override the local file."""
    print('Target', SITE,flush=True)
    email, token = os.getenv('QG_EMAIL'), os.getenv('QG_TOKEN')
    if email and token:
        return email, token, os.getenv('QG_SCOPED')=='1'
    if not token:
        pair = tenant_login()
        if pair:
            if email and email != pair[0]:
                raise RuntimeError('QG_EMAIL conflicts with the tenant login. Unset QG_EMAIL to use ~/.netrc.')
            print('Using ~/.netrc for this site (unscoped token).')
            return pair[0], pair[1], False
    if not sys.stdin.isatty():
        raise RuntimeError('Supply a machine entry for '+urlsplit(SITE).hostname+
                           ' in ~/.netrc or set QG_EMAIL and QG_TOKEN.')
    if not email:
        email = input('Atlassian account email: ').strip()
    scoped = os.getenv('QG_SCOPED')=='1'
    if not token:
        scoped = input('Token with scopes? [Y/n] ').strip().lower() not in ('n','no')
        token = getpass.getpass('Atlassian API token (hidden): ').strip()
    if not email or not token:
        raise RuntimeError('Atlassian login or token missing.')
    return email, token, scoped


def update_lessons(selected=None, plan_only=False):
    update_pages(selected,plan_only,lessons=True)


def update_bibliography(selected=None, plan_only=False):
    update_pages(selected,plan_only,bibliography=True)


def update_pages(selected,plan_only,**scope):
    label = ('Navigation on existing teaching pages.' if scope.get('navigation') else
             'Bibliographies and academic guides.' if scope.get('bibliography') else 'Calculation lessons only.')
    print(label,'Existing spaces. No management or roster changes.')
    jobs = sync('plan',selected=selected,**scope)
    counts = {op:sum(j[0]==op for j in jobs) for op in ('CREATE','UPDATE','SKIP')}
    print('  '.join(f'{op} {n}' for op,n in counts.items()))
    if plan_only or not (counts['CREATE'] or counts['UPDATE']):
        return
    if input('Type PUBLISH to upsert the reviewed pages, or Enter to stop: ').strip() != 'PUBLISH':
        return
    sync('apply',selected=selected,approved=jobs,**scope)
    verify(selected=selected,**scope)


def launch(members=None, selected=None):
    credentials()
    found = inventory()
    want = set(selected or SPACES)
    missing = want - set(found)
    if missing:
        print('Missing or not visible:', ', '.join(sorted(missing)))
        print('New spaces use site defaults. Existing spaces are never deleted or renamed.')
        if input('Type CREATE to request missing spaces, or Enter to stop: ').strip() != 'CREATE':
            return
        sync('provision',selected=missing)
        print('Verify new space access settings in Confluence before publication.')
    if members and 'QGM' in want:
        if input('Confirm QGM visibility is restricted. Type PRIVATE to include member data: ').strip() != 'PRIVATE':
            members = None
    jobs = sync('plan',members,selected)
    if all(op=='SKIP' for op,*_ in jobs):
        print('Already current.')
        for _,k,slug,remote,_ in jobs:
            if SPACES[k][1] == slug:
                print(k,SITE+'/spaces/'+k+'/pages/'+str(remote['id']))
        return
    if input('Type PUBLISH to apply the reviewed plan, or Enter to stop: ').strip() == 'PUBLISH':
        sync('apply',members,selected,approved=jobs)
        verify(members,selected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', nargs='?', default='lessons', choices=['site','site-plan','navigation','navigation-plan','overviews','overviews-plan','bibliography','bibliography-plan','lessons','lesson-plan','preview','inventory','plan','provision','apply','verify','launch'])
    parser.add_argument('--members',help='Private roster JSON outside the checkout')
    parser.add_argument('--space',action='append',choices=[*HOMES,'QQG'],help='Repeat to narrow a remote sync')
    parser.add_argument('--out',default='preview.html')
    args = parser.parse_args()
    if args.mode in ('site','site-plan'):
        if args.members or args.space:
            parser.error('Site commands target only the QQG Overview and use no member data.')
        update_homes(['QQG'],plan_only=args.mode=='site-plan')
        return
    homes = args.mode in ('overviews','overviews-plan')
    if 'QQG' in (args.space or []) and (not homes or args.space!=['QQG']):
        parser.error('Use site or site-plan for the QQG Overview on its own.')
    if 'BIB' in (args.space or []) and not homes:
        parser.error('BIB belongs to the overviews and overviews-plan commands only.')
    if homes and args.members:
        parser.error('Overview publishing never uses member data.')
    navigation = args.mode in ('navigation','navigation-plan')
    if navigation and (args.members or 'QGM' in (args.space or [])):
        parser.error('Navigation excludes QGM and member data.')
    if homes:
        update_homes(args.space,plan_only=args.mode=='overviews-plan')
    elif navigation:
        update_pages(args.space,args.mode=='navigation-plan',navigation=True)
    elif args.mode in ('lessons','lesson-plan'):
        if args.members:
            parser.error('The lesson update excludes member data.')
        update_lessons(args.space,plan_only=args.mode=='lesson-plan')
    elif args.mode in ('bibliography','bibliography-plan'):
        if args.members or 'QGM' in (args.space or []):
            parser.error('The bibliography update excludes QGM and member data.')
        update_bibliography(args.space,plan_only=args.mode=='bibliography-plan')
    elif args.mode == 'preview':
        preview(args.out,args.members)
    elif args.mode == 'inventory':
        inventory()
    elif args.mode == 'launch':
        launch(args.members,args.space)
    elif args.mode == 'verify':
        verify(args.members,args.space)
    else:
        sync(args.mode,args.members,args.space)


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit('Stopped. Re-run the plan if a write was interrupted.')
    except (URLError, RuntimeError, ValueError, KeyError, OSError) as exc:
        sys.exit(f'Stopped: {exc}. Check the inventory and run plan before retrying.')
