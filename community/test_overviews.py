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

    def test_layout(self):
        for key in b.HOMES:
            body = b.overview(key)
            ET.fromstring('<root xmlns:ac="urn:ac" xmlns:ri="urn:ri">'+body+'</root>')
            self.assertNotIn('href="#',body)
        bib = b.overview('BIB')
        self.assertIn('76 readings',bib)
        for k in ('QG','QGR','QGL','QGB','QGC'):
            slug = 'refs'+k.lower()
            self.assertIn(b.title(slug),bib)
            self.assertIn(b.title(slug),b.overview(k))
        self.assertNotIn('roster',bib)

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
