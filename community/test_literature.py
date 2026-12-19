import unittest
from literature import build, review


class TestLiterature(unittest.TestCase):
    def test_generated(self):
        for path,content in build.render().items():
            self.assertEqual(build.read(path),content,str(path))

    def test_handoff(self):
        paper = dict(seed='Anderson:2026', title='Test fixture', via='seed', evidence='abstract',
                     locator='abstract', relation='context', finding='test', limitation='test',
                     url='https://arxiv.org/abs/2608.12210', arxiv='2608.12210v1')
        data = dict(task='QGR-01',date='2026-12-19',conclusion='test',limitations='test',
                    queries=[dict(tool='test',arguments='test',outcome='test')],papers=[paper])
        self.assertEqual(review.review(data)[0][0],'Anderson:2026')
        with self.assertRaises(ValueError):
            review.review(dict(data,papers=[paper,dict(paper,arxiv='2608.12210v2')]))
        with self.assertRaises(ValueError):
            review.review(dict(data,papers=[dict(paper,relation='supports')]))
        with self.assertRaises(ValueError):
            review.review(dict(data,papers=[dict(paper,arxiv='')]))
