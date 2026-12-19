import contextlib
import io
import json
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
import bridge as b


class TestBridge(unittest.TestCase):
    def setUp(self):
        self.db = {}
        self.writes = []
        self.enterContext(patch('bridge.api', self.call))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def call(self, method, path, data=None, **params):
        if path == 'spaces':
            key = params['keys']
            return {'results':[dict(id=key,key=key,homepageId='home')]}
        if method == 'GET':
            if path == 'pages':
                return {'results':[p for p in self.db.values() if p['title']==params['title']
                                   and p['spaceId']==params['space-id']]}
            return self.db[path.split('/')[1]]
        self.writes.append(method)
        if method == 'POST':
            self.assertNotIn('version', data)
            data.update(id=str(len(self.db)+1), version={'number':1})
        else:
            self.assertEqual(data['version']['number'], self.db[data['id']]['version']['number']+1)
        data['body'] = {'storage':data['body']}
        self.db[data['id']] = data
        return data

    def test_repeat_and_change(self):
        b.sync('plan')
        self.assertFalse(self.writes)
        b.sync('apply')
        self.assertEqual(len(self.db),len(b.INDEX))
        self.assertEqual(self.db['2']['parentId'],'1')
        self.writes.clear()
        b.sync('apply')
        self.assertFalse(self.writes)
        render = b.render
        with patch('bridge.render',lambda s,m: render(s,m)+('!' if s=='wave' else '')):
            b.sync('apply')
            b.sync('apply')
        self.assertEqual(self.writes,['PUT'])

    def test_manual_and_unmanaged(self):
        b.sync('apply')
        self.writes.clear()
        self.db['1']['version']['number'] += 1
        with self.assertRaises(RuntimeError):
            b.sync('apply','roster.example.json')
        self.db['1']['body']['storage']['value']='unmanaged'
        with self.assertRaises(RuntimeError):
            b.sync('apply')
        self.assertFalse(self.writes)

    def test_roster(self):
        with tempfile.NamedTemporaryFile(mode='w+') as f:
            p = json.loads((b.ROOT/'roster.example.json').read_text())[0]
            p['name']='<Alice>'
            json.dump([p],f)
            f.flush()
            self.assertIn('&lt;Alice&gt;',b.roster(f.name))
            p['joined']=['QG']
            f.seek(0)
            json.dump([p],f)
            f.truncate()
            f.flush()
            with self.assertRaises(ValueError):
                b.roster(f.name)

    def test_markup(self):
        for s in b.INDEX:
            ET.fromstring('<r xmlns:ac="ac" xmlns:ri="ri">'+b.render(s,'roster.example.json')+'</r>')

    def test_full(self):
        b.sync('apply','roster.example.json')
        b.sync('apply','roster.example.json')
        self.assertEqual(len(self.writes),len(b.INDEX))

    def test_provision(self):
        with patch('bridge.api',return_value={'results':[]}) as api:
            b.sync('provision')
            self.assertEqual(sum(x.args[0]=='POST' for x in api.call_args_list),len(b.SPACES))

    def test_selected_spaces(self):
        b.sync('apply',selected=['QGR'])
        self.assertEqual({r['spaceId'] for r in self.db.values()},{'QGR'})
        b.verify(selected=['QGR'])

    def test_protected_roster(self):
        b.sync('apply')
        b.sync('apply','roster.example.json')
        self.assertEqual(self.writes.count('PUT'),1)
        self.writes.clear()
        b.sync('apply')
        self.assertFalse(self.writes)
        self.assertIn('Example Member',str(self.db))

    def test_inventory_cursor(self):
        with patch('bridge.api',side_effect=[
            {'results':[{'id':'1','key':'QGR','name':'Theory'}],
             '_links':{'next':'https://other.invalid/?cursor=next'}},
            {'results':[]}]) as api:
            self.assertEqual(list(b.inventory()),['QGR'])
            api.assert_called_with('GET','spaces',limit=100,cursor='next')

    def test_drift(self):
        plan=b.sync('plan')
        b.sync('apply',selected=['QG'])
        self.writes.clear()
        with self.assertRaises(RuntimeError):
            b.sync('apply',approved=plan)
        self.assertFalse(self.writes)

    def test_local_management(self):
        from members import update
        with tempfile.TemporaryDirectory() as d:
            file=b.Path(d)/'roster.json'
            update(file,'add','Test Member',['QG'],'Visitor','RG')
            update(file,'join','Test Member',['QG','QGR'])
            update(file,'leave','Test Member',['QG'])
            update(file,'review','Test Member',[])
            row=json.loads(file.read_text())[0]
            self.assertEqual(row['assigned'],[])
            self.assertEqual(row['joined'],['QGR'])
            self.assertTrue(row['reviewed'])
            self.assertEqual(file.stat().st_mode & 0o777,0o600)
            with self.assertRaises(ValueError):
                update(file,'assign','Test Member',['BAD'])
            self.assertEqual(json.loads(file.read_text())[0],row)

    def test_interactive_launch(self):
        with patch.dict(b.os.environ,{'QG_EMAIL':'test','QG_TOKEN':'mock'}), patch('bridge.inventory',return_value=b.SPACES), patch('builtins.input',return_value='PUBLISH'):
            b.launch()
            self.assertEqual(len(self.db),len(b.INDEX))

    def test_gateway(self):
        b.endpoint.cache_clear()
        with patch('bridge.build_opener') as opener:
            opener.return_value.open.return_value.__enter__.return_value.read.return_value='{"cloudId":"11111111-1111-1111-1111-111111111111"}'
            self.assertEqual(b.endpoint(True),'https://api.atlassian.com/ex/confluence/11111111-1111-1111-1111-111111111111/wiki')
            self.assertEqual(b.endpoint(False),b.SITE)
        b.endpoint.cache_clear()

    def test_embedded_publisher(self):
        from bundle import build
        import runpy
        with tempfile.TemporaryDirectory() as d:
            out=b.Path(d)/'qg_publish.py'
            build(out)
            app=runpy.run_path(str(out))
            for slug in b.INDEX:
                self.assertEqual(b.render(slug),app['render'](slug))
            app['preview'](b.Path(d)/'preview.html',None)
            self.assertNotIn('Example Member',(b.Path(d)/'preview.html').read_text())

    def test_bibliography_scope(self):
        self.assertEqual(len(b.bibliography_slugs()),10)
        b.update_bibliography(plan_only=True)
        self.assertFalse(self.writes)
        with patch('builtins.input',return_value=''):
            b.update_bibliography()
        self.assertFalse(self.writes)
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_bibliography(['QGR'])
        self.assertEqual(self.writes,['POST','POST'])
        self.assertEqual(self.db['2']['parentId'],'1')
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_bibliography()
        self.assertEqual(len(self.db),10)
        self.assertFalse(any(row['spaceId']=='QGM' for row in self.db.values()))
        self.writes.clear()
        b.update_bibliography()
        self.assertFalse(self.writes)
        self.db['2']['version']['number'] += 1
        with self.assertRaises(RuntimeError):
            b.update_bibliography()
        self.assertFalse(self.writes)

    def seed_prior_guides(self):
        current = b.render
        with patch('bridge.render',lambda s,m: current(s,m,legacy=True)):
            b.sync('apply')
        self.writes.clear()

    def test_navigation_destinations(self):
        self.assertEqual(sum(b.teaching_page(s) for s in b.INDEX),31)
        for slug,k in b.INDEX.items():
            if not b.teaching_page(slug):
                self.assertEqual(b.render(slug),b.render(slug,legacy=True))
                continue
            for local in [True,False]:
                links = b.lesson_navigation(slug,local)
                body = b.render(slug,local=local)
                self.assertTrue(body.startswith(links) and body.endswith(links))
                self.assertEqual(body.count(links),2)
                for dest in {k,'QG'}:
                    href = '#home'+dest if local else b.SITE+'/spaces/'+dest+'/overview'
                    self.assertEqual(links.count('href="'+href+'"'),1)
                bib = 'refs'+k.lower()
                if local:
                    self.assertIn('href="#'+bib+'"',links)
                else:
                    self.assertIn('ri:space-key="'+k+'" ri:content-title="'+b.title(bib)+'"',links)

    def test_navigation_upgrade(self):
        self.seed_prior_guides()
        original = {p['id']:p['version']['number'] for p in self.db.values()}
        b.update_pages(None,True,navigation=True)
        with patch('builtins.input',return_value=''):
            b.update_pages(None,False,navigation=True)
        self.assertFalse(self.writes)
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_pages(['QGR'],False,navigation=True)
            self.assertEqual(self.writes,['PUT']*9)
            b.update_pages(None,False,navigation=True)
        self.assertEqual(self.writes,['PUT']*31)
        changed = {p['title'] for p in self.db.values() if p['version']['number']!=original[p['id']]}
        self.assertEqual(changed,{b.title(s) for s in b.INDEX if b.teaching_page(s)})
        self.writes.clear()
        b.update_pages(None,False,navigation=True)
        self.assertFalse(self.writes)

    def test_navigation_missing_or_changed(self):
        self.seed_prior_guides()
        for slug in ('refsqgr','identity'):
            i = next(i for i,row in self.db.items() if row['title']==b.title(slug))
            page = self.db.pop(i)
            with self.assertRaises(RuntimeError):
                b.sync('apply',navigation=True)
            self.db[i] = page
        page['version']['number']+=1
        with self.assertRaises(RuntimeError):
            b.sync('apply',navigation=True)
        page['version']['number']-=1
        old = b.page_stamp('identity',b.render('identity',legacy=True))
        storage = page['body']['storage']
        storage['value'] = storage['value'].replace(old,b.page_stamp('identity','other edition'))
        with self.assertRaises(RuntimeError):
            b.sync('apply',navigation=True)
        self.assertFalse(self.writes)

    def test_v5_courses_upgrade(self):
        current = b.render
        with patch('bridge.render',lambda s,m: current(s,m,steps=False)):
            b.sync('apply')
        self.writes.clear()
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_pages(None,False,navigation=True)
        self.assertEqual(self.writes,['PUT']*31)
        self.writes.clear()
        b.update_pages(None,False,navigation=True)
        self.assertFalse(self.writes)

    def test_course_order(self):
        ns = {'ri':'ri'}
        for key,count in dict(QG=4,QGR=9,QGL=5,QGB=7,QGC=6,QGM=0).items():
            course = b.course_order(key)
            self.assertEqual(len(course),count)
            for i,slug in enumerate(course):
                expected = ([course[i-1]] if i else [])+[course[(i+1)%count]]
                footer = b.course_footer(slug,False)
                self.assertIn(f'{key} · Lesson {i+1} of {count}',footer)
                self.assertEqual('← Previous' in footer,i>0)
                self.assertEqual('Next →' in footer,i+1<count)
                self.assertEqual('Restart course' in footer,i+1==count)
                remote = ET.fromstring('<r xmlns:ac="ac" xmlns:ri="ri">'+footer+'</r>')
                links = remote.findall('.//ri:page',ns)
                self.assertEqual([p.get('{ri}content-title') for p in links],[b.title(s) for s in expected])
                self.assertTrue(all(p.get('{ri}space-key')==key for p in links))
                local = ET.fromstring(b.course_footer(slug,True))
                self.assertEqual([a.get('href') for a in local.findall('a')],['#'+s for s in expected])
                self.assertEqual(b.render(slug).count(footer),1)
                self.assertEqual(b.render(slug).replace(footer,''),b.render(slug,steps=False))

    def test_lesson_scope(self):
        lessons=b.lesson_slugs()
        self.assertEqual(len(lessons),28)
        self.assertTrue(all(b.INDEX[s]!='QGM' for s in lessons))
        for slug in lessons:
            section=b.render(slug).split('<h2>Reproduce this calculation</h2>')[1]
            for term in ['Source','Requirements','Expected output','Validation','Open question','aa39aa6','python3']:
                self.assertIn(term,section)
            self.assertEqual(section.count('<pre>'),2)
        b.sync('apply','roster.example.json')
        self.writes.clear()
        untouched=[p for p in self.db.values() if p['spaceId']=='QGM']
        for page in untouched:
            page['version']['number'] += 3
        b.update_lessons(plan_only=True)
        b.update_lessons()
        self.assertFalse(self.writes)

    def test_restore_one_lesson(self):
        b.sync('apply')
        del self.db[next(i for i,row in self.db.items() if row['title']==b.title('seminar'))]
        self.writes.clear()
        # Keep generated IDs unique in the mock after dropping the seminar.
        self.db['parked'] = dict(id='x',title='Independent notes',spaceId='QG')
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_lessons(['QG'])
        self.assertEqual(self.writes,['POST'])
        self.assertEqual(self.db[str(len(self.db))]['parentId'],'1')

    def test_lesson_no_spaces(self):
        with patch('bridge.api',return_value={'results':[]}) as api:
            with self.assertRaises(RuntimeError):
                b.update_lessons()
            self.assertTrue(all(c.args[0]=='GET' for c in api.call_args_list))
