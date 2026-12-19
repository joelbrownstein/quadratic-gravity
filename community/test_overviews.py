import contextlib
import copy
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET
import bridge as b


class OverviewTest(unittest.TestCase):
    def setUp(self):
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.tmp = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.spaces = {k:dict(id=str(i),key=k,status='current',homepageId=str(i+100))
                       for i,k in enumerate(b.HOMES,1)}
        self.docs = {sp['homepageId']:dict(id=sp['homepageId'],spaceId=sp['id'],status='current',
                     title='Legacy '+k,version={'number':9},body={'storage':{'value':'<p>Archive</p>'}})
                     for k,sp in self.spaces.items()}
        for i,(s,k) in enumerate(b.INDEX.items(),200):
            self.docs[str(i)] = dict(id=str(i),title=b.title(s),spaceId=self.spaces[k]['id'],status='current',
                                     version={'number':1},body={'storage':{'value':'course content'}})
        self.writes = []
        self.enterContext(patch('bridge.api',self.call))

    def call(self,method,path,data=None,**query):
        if method=='GET':
            if path=='spaces':
                return dict(results=[copy.deepcopy(self.spaces[query['keys']])])
            if path=='pages':
                return dict(results=[copy.deepcopy(p) for p in self.docs.values()
                            if p['title']==query['title'] and p['spaceId']==query['space-id']])
            return copy.deepcopy(self.docs[path.split('/')[1]])
        self.writes.append((method,path))
        if method=='PUT':
            self.assertEqual(path,'pages/'+data['id'])
            prev = self.docs[data['id']]
            self.assertEqual(data['title'],prev['title'])
            self.assertEqual(data['version']['number'],prev['version']['number']+1)
            self.assertNotIn('parentId',data)
        else:
            self.assertTrue(data['parentId'] in self.docs)
            data.update(id=str(len(self.docs)+1000),version=dict(number=1))
        data['body'] = dict(storage=data['body'])
        self.docs[data['id']] = data
        return copy.deepcopy(data)

    def publish(self,keys=None):
        with patch('builtins.input',return_value='PUBLISH'):
            b.update_homes(keys,backup_root=self.tmp)

    def add_site(self):
        self.spaces['QQG'] = dict(id='8',key='QQG',status='current',homepageId='108')
        self.docs['108'] = dict(id='108',spaceId='8',status='current',title='Existing site home',
                                version={'number':17},body={'storage':{'value':'<p>Previous home</p>'}})

    def test_site_contents_and_links(self):
        targets = set()
        native = b.overview('QQG',targets=targets)
        ET.fromstring('<root xmlns:ac="urn:ac" xmlns:ri="urn:ri">'+native+'</root>')
        self.assertEqual({s[4:] for s in targets if s.startswith('home')},set(b.HOMES))
        self.assertIn('5 courses · 31 lessons · 28 reproducible calculations · 86 readings',native)
        self.assertNotIn('href="#',native)
        self.assertNotIn('roster',native.lower())
        self.assertNotIn('QG_TOKEN',native)
        local = ET.fromstring('<root>'+b.site_home(True)+'</root>')
        self.assertEqual(len(local.findall('./table/tbody/tr')),5)
        for k in ('QG','QGR','QGL','QGB','QGC'):
            for slug in (b.course_order(k)[0],'refs'+k.lower()):
                self.assertIn(slug,targets)
                self.assertIn(b.title(slug),native)
                self.assertIsNotNone(local.find(f'.//a[@href="#{slug}"]'))

    def test_site_replaces_only_qqg_after_review(self):
        self.add_site()
        before = copy.deepcopy(self.docs)
        b.update_homes(['QQG'],plan_only=True,backup_root=self.tmp)
        with patch('builtins.input',return_value=''):
            b.update_homes(['QQG'],backup_root=self.tmp)
        self.assertFalse(self.writes)
        self.assertFalse(list(self.tmp.iterdir()))
        self.publish(['QQG'])
        self.assertEqual(self.writes,[('PUT','pages/108')])
        self.assertEqual(self.docs['108']['version']['number'],18)
        self.assertEqual(self.docs['108']['title'],before['108']['title'])
        self.assertIn('qg-home/QQG/',self.docs['108']['body']['storage']['value'])
        self.assertTrue(all(self.docs[k]==v for k,v in before.items() if k!='108'))
        path, = self.tmp.rglob('QQG.json')
        self.assertEqual(json.loads(path.read_text())['body'],before['108']['body'])
        self.writes.clear()
        self.publish(['QQG'])
        self.assertFalse(self.writes)
        self.docs['108']['version']['number']+=1
        with self.assertRaises(RuntimeError):
            self.publish(['QQG'])
        self.assertFalse(self.writes)

    def test_missing_site_destination_prevents_writes(self):
        self.add_site()
        del self.docs[next(pid for pid,doc in self.docs.items() if doc['title']==b.title('refsqgb'))]
        with self.assertRaises(RuntimeError):
            self.publish(['QQG'])
        self.assertFalse(self.writes)

    def test_site_cli_isolation(self):
        for mode in ('site-plan','site'):
            with patch('sys.argv',['bridge.py',mode]), patch('bridge.update_homes') as publish:
                b.main()
                publish.assert_called_once_with(['QQG'],plan_only=mode=='site-plan')
        for opts in (['site','--space','QG'], ['site','--members','x'],
                     ['overviews','--space','QG','--space','QQG'],['apply','--space','QQG']):
            with patch('sys.argv',['bridge.py',*opts]),contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit):
                b.main()
        self.assertFalse(self.writes)

    def test_default_overviews_exclude_site(self):
        self.add_site()
        self.publish()
        self.assertEqual(len(self.writes),7)
        self.assertNotIn(('PUT','pages/108'),self.writes)

    def test_layout(self):
        for key in b.HOMES:
            body = b.overview(key)
            ET.fromstring('<root xmlns:ac="urn:ac" xmlns:ri="urn:ri">'+body+'</root>')
            self.assertNotIn('href="#',body)
        bib = b.overview('BIB')
        self.assertIn('86 readings',bib)
        for k in ('QG','QGR','QGL','QGB','QGC'):
            slug = 'refs'+k.lower()
            self.assertIn(b.title(slug),bib)
            self.assertIn(b.title(slug),b.overview(k))
        self.assertNotIn('roster',bib)

    def test_numbered_contents(self):
        ns = {'ri':'urn:ri'}
        for k in b.SPACES:
            with self.subTest(space=k):
                order = [s for s in b.SPACES[k][1:] if not s.startswith('refs')]
                targets = set()
                native = b.overview(k,targets=targets)
                self.assertTrue(set(order).issubset(targets))
                xml = ET.fromstring('<root xmlns:ac="urn:ac" xmlns:ri="urn:ri">'+native+'</root>')
                items = xml.findall('./ol/li')
                self.assertEqual(len(items),len(order))
                pages = [item.find('.//ri:page',ns) for item in items]
                self.assertEqual([p.get('{urn:ri}content-title') for p in pages],[b.title(s) for s in order])
                self.assertTrue(all(p.get('{urn:ri}space-key')==k for p in pages))
                reader = ET.fromstring('<root>'+b.overview(k,True)+'</root>')
                links = reader.findall('./ol/li/p/a')
                self.assertEqual([a.get('href') for a in links],['#'+s for s in order])
                if k=='QGM':
                    self.assertNotIn('Start lesson',native)
                    continue
                self.assertEqual(reader.find('./p[@class="actions"]/strong/a').get('href'),'#'+order[0])
                for n,slug in enumerate(order,1):
                    self.assertIn(f'{k} · Lesson {n} of {len(order)}',b.course_footer(slug,False))
                    self.assertEqual(links[n-1].text,b.title(slug).split(' | ')[-1])

    def test_order_follows_course_changes(self):
        sequence = list(b.SPACES['QGR'])
        sequence[2],sequence[3] = sequence[3],sequence[2]
        with patch.dict(b.SPACES,QGR=sequence):
            doc = ET.fromstring('<root>'+b.overview('QGR',True)+'</root>')
            self.assertEqual(doc.findall('./ol/li/p/a')[1].get('href'),'#basis')
            self.assertIn('href="#basis"',b.course_footer('theory',True))

    def test_reference_directory_numbering(self):
        doc = ET.fromstring('<root>'+b.overview('BIB',True)+'</root>')
        entries = doc.findall('./table/tbody/tr/th/p/strong')
        self.assertEqual([entry.text for entry in entries],[f'{i}. ' for i in range(1,6)])
        self.assertEqual([entry.find('a').get('href') for entry in entries],
                         ['#refsqg','#refsqgr','#refsqgl','#refsqgb','#refsqgc'])

    def test_repeat_backup_and_scope(self):
        old = copy.deepcopy(self.docs)
        b.update_homes(plan_only=True,backup_root=self.tmp)
        with patch('builtins.input',return_value=''):
            b.update_homes(backup_root=self.tmp)
        self.assertFalse(self.writes)
        self.assertFalse(list(self.tmp.iterdir()))
        self.publish()
        self.assertEqual(len(self.writes),7)
        self.assertEqual({route for _,route in self.writes},{'pages/'+s['homepageId'] for s in self.spaces.values()})
        for key,space in self.spaces.items():
            backup, = self.tmp.rglob(key+'.json')
            self.assertEqual(backup.stat().st_mode & 0o777,0o600)
            doc = json.loads(backup.read_text())
            self.assertEqual(doc['body'],old[space['homepageId']]['body'])
        self.writes.clear()
        self.publish()
        self.assertFalse(self.writes)

    def test_bib_only(self):
        self.publish(['BIB'])
        self.assertEqual(self.writes,[('PUT','pages/'+self.spaces['BIB']['homepageId'])])
        self.docs[self.spaces['BIB']['homepageId']]['version']['number']+=1
        with self.assertRaises(RuntimeError):
            self.publish()
        self.assertEqual(len(self.writes),1)

    def test_previous_release(self):
        for pid in list(self.docs):
            if 'bibliograph' in self.docs[pid]['title'].lower():
                del self.docs[pid]
        with self.assertRaises(RuntimeError):
            self.publish(['BIB'])
        self.assertFalse(self.writes)
        self.publish()
        self.assertEqual([m for m,_ in self.writes],['POST']*5+['PUT']*7)
        for p in self.docs.values():
            if 'bibliograph' in p['title'].lower():
                self.assertIn('qg-v1/refs',p['body']['storage']['value'])
        self.writes.clear()
        self.publish()
        self.assertFalse(self.writes)

    def test_changed_during_review(self):
        def changed(prompt):
            self.docs['101']['version']['number']+=1
            return 'PUBLISH'
        with patch('builtins.input',side_effect=changed),self.assertRaises(RuntimeError):
            b.update_homes(backup_root=self.tmp)
        self.assertFalse(self.writes)

    def test_wrong_home_and_missing_page(self):
        original = self.spaces['QG']['homepageId']
        self.spaces['QG']['homepageId']='102'
        with self.assertRaises(RuntimeError):
            self.publish()
        self.spaces['QG']['homepageId']=original
        self.docs['101']['body']['storage']['value']='qg-v1/commons/test'
        with self.assertRaises(RuntimeError):
            self.publish()
        self.docs['101']['body']['storage']['value']='legacy'
        del self.docs['200']
        with self.assertRaises(RuntimeError):
            self.publish()
        self.assertFalse(self.writes)
