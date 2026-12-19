import csv
import io
import unittest
from literature import audit, build


class CourseBibliography(unittest.TestCase):
    def test_course_records_are_separate(self):
        original = {'a': {'year':'2024'}}
        edits = {'a': {'year':'2025','doi':'10.1234/example'}}
        teaching = build.course_records(original,{'b':{}},edits)
        self.assertEqual(original,{'a': {'year':'2024'}})
        self.assertEqual(teaching['a'],edits['a'])
        for supplement, updates in [({'a':{}},{}), ({},{'x':{}}), ({},{'a':{'title':'x'}}),
                                    ({},{'a':{'year':'25'}})]:
            with self.subTest(updates=updates), self.assertRaises(ValueError):
                build.course_records(original,supplement,updates)
        with self.assertRaises(ValueError):
            build.course_records(teaching,{},edits)

    def test_background_and_evidence_links(self):
        files = build.render()
        for path,value in files.items():
            self.assertEqual(build.read(path),value,path.name)
        rows = list(csv.DictReader(io.StringIO(files[build.HERE/'index.csv'])))
        supplement = build.bibtex(build.read(build.HERE/'references.bib'))
        self.assertEqual(len(rows),len(supplement)+len(build.bibtex(build.read(build.ROOT/'references.bib'))))
        self.assertEqual({r['key'] for r in rows if r['first_use']},set(build.first_uses()))
        for row in rows:
            if row['key'] in supplement:
                self.assertFalse(row['first_use'])
                self.assertIn('/main/community/literature/references.bib#L',row['bibtex'])
                self.assertIn('BIB-01-Review.md#L',row['project_note'])
        self.assertIn('[Erratum](https://doi.org/10.1016/j.cpc.2006.12.001)',files[build.COMM/'pages/refsqgl.md'])

    def test_record_aliases(self):
        _,tasks,ids,_,records = audit.baseline()
        for key,preprint,report in [('LVK:GWTC5','2605.27225','P2600152'),
                                    ('LVK:GWTC5Tests','2607.19293','P2500781')]:
            self.assertEqual(ids[preprint],key)
            self.assertIn(report,build.read(build.COMM/'pages/refsqgb.md'))
        self.assertEqual(ids['10.1103/physrevd.48.r3427'],'Wald:1993')
        self.assertEqual(records['Jense:2024']['year'],'2025')
        self.assertFalse(any(t.endswith(' / check / 2612.13401') for t in tasks))
