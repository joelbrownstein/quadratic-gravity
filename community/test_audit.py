import unittest
from literature import audit


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.data = audit.template('2026-11-01','2026-12-19')
        self.data.update(bond_coverage='test fixture',limitations='offline fixture')
        self.data['queries'] = {
            q: dict(provider=p,tool='fixture',arguments='test',outcome='test',status='done')
            for q,p in [('q1','Bond'),('q2','publisher')]}
        for key,task in self.data['tasks'].items():
            task.update(status='done',queries=['q1','q2'],note='test fixture '+key)
        self.entry = dict(space='QGR',title='Test fixture title',seed='Buccio:2024',
                          arxiv='2001.00001v1',doi='',queries=['q1'],evidence='abstract',
                          url='https://example.invalid',locator='abstract',recommendation='defer',
                          reason='test fixture')

    def test_dynamic_task_coverage(self):
        self.assertFalse(audit.check(self.data)[0])
        topics = {(r['space'],r['topic']) for r in audit.read_csv(audit.FILES[0])}
        for space,topic in topics:
            for kind in ['foundations','recent']:
                self.assertIn(f'{space} / {topic} / {kind}',self.data['tasks'])
        self.data['tasks']['QGR / revisions']['status']='partial'
        self.assertEqual(audit.check(self.data)[0],['QGR / revisions'])
        del self.data['tasks']['QGR / revisions']
        with self.assertRaises(ValueError):
            audit.check(self.data)

    def test_evidence(self):
        for task,refs in [('QGL / journal checks',['q1']),('QGR / revisions',['q2']),
                          ('QGB / forward citations',['missing'])]:
            with self.subTest(task=task):
                row = self.data['tasks'][task]
                row['queries']=refs
                with self.assertRaises(ValueError):
                    audit.check(self.data)
                row['queries']=['q1','q2']
        self.data['queries']['q1']['status']='partial'
        with self.assertRaises(ValueError):
            audit.check(self.data)

    def test_snapshot(self):
        with self.assertRaises(ValueError):
            audit.check(dict(self.data,baseline='stale'))
        with self.assertRaises(ValueError):
            audit.template('2026-12-19','2026-11-01')

    def test_match_and_deduplicate(self):
        def run(*papers):
            return audit.check(dict(self.data,papers=list(papers)))
        for kind,ident,key in [('arxiv','2403.02397v2','Buccio:2024'),
                               ('doi','https://doi.org/10.1103/physrevd.16.953','Stelle:1977ry'),
                               ('arxiv','2510.18733','Liu:2026')]:
            row = dict(self.entry,arxiv='',recommendation='covered')
            row[kind]=ident
            self.assertEqual(run(row)[1][0][2],key)
            with self.assertRaises(ValueError):
                run(dict(row,recommendation='bibliography'))
        with self.assertRaises(ValueError):
            run(self.entry,dict(self.entry,title='New title',arxiv='2001.00001v3'))
        with self.assertRaises(ValueError):
            run(dict(self.entry,recommendation='manuscript'))
        key = 'Buccio:2024'
        title = audit.baseline()[-1][key]['title']
        self.assertTrue(run(dict(self.entry,title=title.upper()))[0])
