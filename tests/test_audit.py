import ast
import json
import math
import tempfile
import unittest
from pathlib import Path

from audit.evaluate_challenge import DATA, retrieval_metrics, score_answer, verify_dataset
from raglab.audited import AuditedPipeline, routing_evidence
from raglab.core import Chunk


class AuditMetricsTests(unittest.TestCase):
    def test_independent_graded_metrics(self):
        result = retrieval_metrics(['noise','b','a'], {'a':3,'b':1}, 3)
        self.assertAlmostEqual(result['precision'], 2/3)
        self.assertEqual(result['recall'], 1)
        self.assertEqual(result['mrr'], .5)
        self.assertAlmostEqual(result['ndcg'], (1/math.log2(3)+7/2)/(7+1/math.log2(3)))

    def test_unanswerable_and_duplicates(self):
        self.assertIsNone(retrieval_metrics(['x'], {}, 3)['recall'])
        self.assertEqual(retrieval_metrics(['a','a'], {'a':2}, 3)['precision'], 1/3)
        self.assertEqual(retrieval_metrics([], {'a':2}, 1)['mrr'], 0)

    def test_abstention_cannot_replace_clarification(self):
        case = dict(expected_action='clarify', qrels={'a':2,'b':2}, accepted_values=[])
        self.assertFalse(score_answer(dict(action='abstain',text='',citations=[]),case,{}))

    def test_wrong_and_right_fact_together_rejected(self):
        text = 'Referrals go to the Jade desk.'
        case = dict(expected_action='answer', qrels={'a':2}, accepted_values=['Jade desk'])
        citation = dict(doc_id='a', start=0, end=len(text), quote=text)
        prediction = dict(action='answer', text='Jade desk and Fake desk', citations=[citation])
        self.assertFalse(score_answer(prediction,case,{'a':dict(text=text)}))
        prediction['text'] = 'Jade desk'
        self.assertTrue(score_answer(prediction,case,{'a':dict(text=text)}))
        prediction['citations'][0]['quote'] = 'Invented evidence'
        self.assertFalse(score_answer(prediction,case,{'a':dict(text=text)}))

    def test_conflict_requires_both_sources(self):
        text = 'Referrals go to the Jade desk.'
        case = dict(expected_action='conflict', qrels={'a':2,'b':2}, accepted_values=[])
        p = dict(action='conflict',text='Documents disagree.',citations=[dict(doc_id='a',start=0,end=len(text),quote=text)])
        self.assertFalse(score_answer(p,case,{'a':dict(text=text),'b':dict(text=text)}))

    def test_frozen_dataset_integrity(self):
        verify_dataset()

    def test_inference_does_not_import_labels(self):
        path = Path(__file__).resolve().parents[1]/'raglab/audited.py'
        imports = [ast.unparse(n) for n in ast.walk(ast.parse(path.read_text())) if isinstance(n,(ast.Import,ast.ImportFrom))]
        self.assertFalse(any('audit' in i or 'evaluate' in i or 'data import' in i for i in imports))


class AuditedBehaviorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pipeline = AuditedPipeline(DATA/'documents')

    def test_non_referral_phrase_is_not_evidence(self):
        text = 'The staff lunch order must go to the Orange desk.'
        chunk = Chunk('x:0','x','',text,0,len(text),{})
        self.assertEqual(routing_evidence(chunk), [])

    def test_missing_patient_group_requires_clarification(self):
        _, p = self.pipeline.run('Which desk handles sleep referrals?')
        self.assertEqual(p['action'],'clarify')
        self.assertEqual({c['doc_id'] for c in p['citations']},{'sleep-adult','sleep-child'})

    def test_conflicting_current_documents_not_arbitrarily_resolved(self):
        _, p = self.pipeline.run('Where should adult nutrition referrals go?')
        self.assertEqual(p['action'],'conflict')
        self.assertEqual({c['doc_id'] for c in p['citations']},{'nutrition-a','nutrition-b'})

    def test_known_service_unsupported_intent_abstains(self):
        _, p = self.pipeline.run('What telephone number should I call for an adult sleep referral?')
        self.assertEqual(p['action'],'abstain')

    def test_citations_are_source_quotes(self):
        _, p = self.pipeline.run('Where do adult sleep referrals go?')
        self.assertEqual(p['action'],'answer')
        for c in p['citations']:
            source = json.loads(Path(c['source']).read_text())['text']
            self.assertIn(c['quote'],source[c['start']:c['end']])

    def test_counterfactual_destination_follows_new_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for source in (DATA/'documents').glob('*.json'):
                d = json.loads(source.read_text())
                d['text'] = d['text'].replace('Indigo desk','Jade desk')
                (folder/source.name).write_text(json.dumps(d))
            pipeline = AuditedPipeline(folder)
            _, p = pipeline.run('Where do adult sleep referrals go?')
            self.assertEqual(p['action'],'answer')
            self.assertIn('Jade desk',p['text'])
            self.assertNotIn('Indigo',p['text'])

    def test_no_perfect_score_requirement(self):
        # This known limitation should remain an explicit refusal, not a fabricated composite answer.
        _, p = self.pipeline.run('Give the desks for adult sleep and East campus adult pain referrals.')
        self.assertEqual(p['action'],'abstain')


if __name__ == '__main__':
    unittest.main()
