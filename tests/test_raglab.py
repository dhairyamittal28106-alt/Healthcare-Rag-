import json
import math
import tempfile
import unittest
from pathlib import Path

from raglab.core import Index, answer, chunk_text, extract, ingest
from raglab.data import generate
from raglab.evaluate import metrics, f1


class UnitTests(unittest.TestCase):
    def test_graded_metrics_by_hand(self):
        actual = metrics(['wrong', 'b', 'a'], {'a': 3, 'b': 1}, 3)
        self.assertAlmostEqual(actual['precision'], 2/3)
        self.assertEqual(actual['recall'], 1)
        self.assertEqual(actual['mrr'], .5)
        self.assertAlmostEqual(actual['ndcg'], (1/math.log2(3)+7/2)/(7+1/math.log2(3)))

    def test_duplicates_do_not_inflate_metrics(self):
        self.assertEqual(metrics(['a', 'a', 'a'], {'a': 1})['precision'], 1/3)

    def test_empty_and_unanswerable(self):
        self.assertEqual(metrics([], {'a': 1})['recall'], 0)
        self.assertIsNone(metrics(['x'], {})['ndcg'])
        self.assertTrue(answer('unknown', [])['abstained'])

    def test_f1(self):
        self.assertEqual(f1('', ''), 1)
        self.assertEqual(f1('alpha', ''), 0)
        self.assertAlmostEqual(f1('alpha beta', 'alpha gamma'), .5)

    def test_chunk_offsets_overlap_and_tail(self):
        text = '  '+ ' '.join(f'word{i}' for i in range(25))+'  '
        chunks = chunk_text('doc', text, size=10, overlap=3)
        self.assertEqual(chunks[-1].text.split()[-1], 'word24')
        for c in chunks:
            self.assertEqual(text[c.start:c.end], c.text)
        self.assertEqual(chunks[0].text.split()[-3:], chunks[1].text.split()[:3])

    def test_section_boundaries(self):
        text = '# Heading\n\nFirst paragraph.\n\nSecond paragraph.'
        chunks = chunk_text('doc', text, section=True)
        self.assertEqual(len(chunks), 3)
        self.assertEqual(chunks[-1].text, 'Second paragraph.')

    def test_invalid_chunk_configuration(self):
        with self.assertRaises(ValueError):
            chunk_text('doc', 'text', size=4, overlap=4)

    def test_extraction_validation_and_formats(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            (p/'doc.md').write_text('# Unicode café', encoding='utf-8')
            self.assertEqual(extract(p/'doc.md')[1], '# Unicode café')
            (p/'bad.json').write_text('{"id":"bad"}')
            with self.assertRaises(ValueError):
                extract(p/'bad.json')
            with self.assertRaises(ValueError):
                extract(p/'bad.pdf')

    def test_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            for name in ('a', 'b'):
                (p/f'{name}.json').write_text(json.dumps({'id':'same', 'text':'nonempty document'}))
            with self.assertRaises(ValueError):
                ingest(p)


class RegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.tmp.name)
        generate(cls.root)
        cls.index = Index(ingest(cls.root/'data'/'documents', section=True))
        cls.questions = json.loads((cls.root/'data'/'evaluation.json').read_text())

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_development_accuracy_floor(self):
        # Development cases gate changes; the held-out benchmark is reported separately.
        for strategy in ('keyword', 'semantic', 'hybrid'):
            correct, count = 0, 0
            for q in self.questions:
                if q['split'] != 'dev':
                    continue
                hits = self.index.search(q['question'], strategy, improved=True)
                prediction = answer(q['question'], hits, improved=True)
                correct += prediction['text'] == q['answer']
                count += 1
            self.assertGreaterEqual(correct/count, .95, strategy)

    def test_archived_and_wrong_cohort_excluded(self):
        hits = self.index.search('Which desk receives the pediatric diabetes referral?', improved=True)
        self.assertTrue(hits)
        for chunk, _ in hits:
            self.assertEqual(chunk.metadata['status'], 'current')
            self.assertEqual(chunk.metadata['cohort'], 'pediatric')

    def test_citation_is_real_source_evidence(self):
        query = 'Where should an adult glucose monitoring referral go?'
        result = answer(query, self.index.search(query, 'hybrid', improved=True), improved=True)
        self.assertFalse(result['abstained'])
        citation = result['citation']
        text = json.loads(Path(citation['source']).read_text())['text']
        self.assertIn(result['text'], text[citation['start']:citation['end']])

    def test_unknown_and_empty_queries_abstain(self):
        for query in ('', 'Which desk handles adult dental referrals?', 'nonsense xyz'):
            self.assertEqual(self.index.search(query, improved=True), [])

    def test_invalid_search_arguments(self):
        with self.assertRaises(ValueError):
            self.index.search('diabetes', k=0)
        with self.assertRaises(ValueError):
            self.index.search('diabetes', strategy='invalid')

    def test_split_disjoint_topics(self):
        groups = {split: {doc.split('-')[0] for q in self.questions if q['split']==split
                         for doc in q['qrels']} for split in ('dev','test')}
        self.assertFalse(groups['dev'] & groups['test'])


if __name__ == '__main__':
    unittest.main()
