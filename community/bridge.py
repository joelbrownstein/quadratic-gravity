"""Small Confluence Cloud v2 publisher. Python 3.11+, standard library."""
import argparse
from functools import lru_cache
import getpass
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


def render(slug, members=None, local=False):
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
        if trail:
            out.insert(0, '<p>'+inline(' · '.join(trail),False)+'</p>')
        if slug == root:
            children = [s for s in SPACES[INDEX[slug]][2:]]
            out.append('<h2>In this space</h2><ul>'+''.join(
                '<li>'+inline(f'[{title(s)}]({s}.md)',False)+'</li>' for s in children)+'</ul>')
    return ''.join(out)


def preview(path, members):
    nav, pages = [], []
    for key, (name, *slugs) in SPACES.items():
        nav.append(f'<details><summary><b>{key}</b> &nbsp; {escape(name)}</summary>')
        for i, slug in enumerate(slugs):
            heading = escape(title(slug))
            label = heading.split(' | ')[-1] if i else 'Overview'
            nav.append(f'<a href="#{slug}">{label}</a>')
            next_link = (f'<a href="#{slugs[i+1]}">Next · {escape(title(slugs[i+1]).split(" | ")[-1])} →</a>'
                         if i+1<len(slugs) else '<a href="#commons">Back to Commons</a>')
            pages.append(f'<article id="{slug}"><small><a href="#{slugs[0]}">{key} / {escape(name)}</a> &nbsp; · &nbsp; {i+1:02} / {len(slugs):02}</small>'
                         f'<h1>{heading}</h1>{render(slug,members,True)}'
                         f'<footer><a href="#{slugs[0]}">↑ {key} overview</a>{next_link}</footer></article>')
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
    if not os.getenv('QG_EMAIL') or not os.getenv('QG_TOKEN'):
        raise RuntimeError('Credentials missing. Run python3 bridge.py launch for a private prompt.')
    url = endpoint(os.getenv('QG_SCOPED')=='1') + '/api/v2/' + route + ('?' + urlencode(query) if query else '')
    auth = os.environ['QG_EMAIL'] + ':' + os.environ['QG_TOKEN']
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


def sync(mode, members=None, selected=None, approved=None, lessons=False, bibliography=False):
    if lessons and bibliography:
        raise ValueError('Choose one scope')
    targets = bibliography_slugs() if bibliography else lesson_slugs() if lessons else set(INDEX)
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
        for slug in pages:
            if slug not in bodies:
                continue
            old = lookup('pages', **{'space-id':space['id'],'title':title(slug),'status':'current'})
            if slug == 'roster' and old and not members:
                print('PRESERVE existing roster · no private input')
                continue
            stamp = 'qg-v1/' + slug + '/' + hashlib.sha256(bodies[slug].encode()).hexdigest()[:24]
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



def verify(members=None, selected=None, lessons=False, bibliography=False):
    jobs = sync('plan',members,selected,lessons=lessons,bibliography=bibliography)
    if any(op != 'SKIP' for op,*_ in jobs):
        raise RuntimeError('Remote differences remain. Review the plan before reapplying.')
    print('Verified',len(jobs),'page revisions. No updates pending.')
    for _,k,slug,remote,_ in jobs:
        if SPACES[k][1] == slug:
            print(k,SITE+'/spaces/'+k+'/pages/'+str(remote['id']))


def credentials():
    print('Target', SITE,flush=True)
    if not os.getenv('QG_EMAIL'):
        os.environ['QG_EMAIL'] = input('Atlassian account email: ').strip()
    if not os.getenv('QG_TOKEN'):
        if not sys.stdin.isatty():
            raise RuntimeError('A terminal is required for the private token prompt.')
        scoped = input('Token with scopes? [Y/n] ').strip().lower()
        os.environ['QG_SCOPED'] = '0' if scoped in ('n','no') else '1'
        os.environ['QG_TOKEN'] = getpass.getpass('Atlassian API token (hidden): ').strip()


def update_lessons(selected=None, plan_only=False):
    update_pages(selected,plan_only,lessons=True)


def update_bibliography(selected=None, plan_only=False):
    update_pages(selected,plan_only,bibliography=True)


def update_pages(selected,plan_only,**scope):
    print('Bibliographies and academic overviews.' if scope.get('bibliography') else 'Calculation lessons only.',
          'Existing spaces. No management or roster changes.')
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
    parser.add_argument('mode', nargs='?', default='lessons', choices=['bibliography','bibliography-plan','lessons','lesson-plan','preview','inventory','plan','provision','apply','verify','launch'])
    parser.add_argument('--members',help='Private roster JSON outside the checkout')
    parser.add_argument('--space',action='append',choices=list(SPACES),help='Repeat to narrow a remote sync')
    parser.add_argument('--out',default='preview.html')
    args = parser.parse_args()
    if args.mode not in ('preview','launch') and sys.stdin.isatty():
        credentials()
    if args.mode in ('lessons','lesson-plan'):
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
