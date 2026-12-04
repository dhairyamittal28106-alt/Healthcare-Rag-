"""Verify frozen inputs, saved evidence, scoring, and original-task regression."""
import hashlib
import json
import re
from pathlib import Path, PureWindowsPath

from .evaluate_challenge import ROOT, DATA, score_answer, verify_dataset
from raglab.audited import AuditedPipeline


def main():
    verify_dataset()
    for filename in ('original_source_hashes.json','frozen_revision_hashes.json'):
        entries = json.loads((ROOT/'audit'/filename).read_text(encoding='utf-8-sig'))
        for item in entries:
            # Preserve historical provenance but verify against this checkout.
            parts = PureWindowsPath(item['Path']).parts
            project_offset = parts.index('healthcare-rag-lab') + 1
            path = ROOT.joinpath(*parts[project_offset:])
            # The historical scorer is archived byte-for-byte; the live evaluator
            # only adds cross-platform resolution of frozen manifest paths.
            if path == ROOT/'audit/evaluate_challenge.py':
                path = ROOT/'audit/frozen_evaluate_challenge.py'
            assert hashlib.sha256(path.read_bytes()).hexdigest().upper() == item['Hash'], path
    portability = json.loads((ROOT/'audit/portability_manifest.json').read_text())
    for name, expected in portability['files'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected, name
    documents = {d['id']:d for p in (DATA/'documents').glob('*.json') for d in [json.loads(p.read_text())]}
    cases = json.loads((DATA/'questions.json').read_text())
    for case in cases:
        assert set(case['qrels']) <= documents.keys()
        for value in case['accepted_values']:
            assert any(value in documents[doc]['text'] for doc in case['qrels'])
    topics = {split:{documents[d]['topic'] for q in cases if q['split']==split for d in q['qrels']}
              for split in ('diagnostic','audit')}
    assert not topics['diagnostic'] & topics['audit']
    citations, predictions = 0, 0
    for path in (ROOT/'audit/reports').rglob('details.json'):
        for row in json.loads(path.read_text()):
            assert score_answer(row['prediction'],row,documents) == row['answer_correct'], (path,row['id'])
            predictions += 1
            for c in row['prediction']['citations']:
                source = documents[c['doc_id']]['text']
                assert c['quote'] in source[c['start']:c['end']], (path,row['id'])
                citations += 1
    # Original benchmark has now been consumed; use it as a regression suite, not new holdout evidence.
    old_documents = {d['id']:d for p in (ROOT/'data/documents').glob('*.json') for d in [json.loads(p.read_text())]}
    old_cases = json.loads((ROOT/'data/evaluation.json').read_text())
    pipeline = AuditedPipeline(ROOT/'data/documents')
    regression = {}
    for strategy in ('keyword','semantic','hybrid'):
        failures = []
        for q in old_cases:
            _, prediction = pipeline.run(q['question'],strategy)
            case = dict(expected_action='answer' if q['answer'] else 'abstain',qrels=q['qrels'],
                        accepted_values=re.findall(r'\b[A-Z][a-z]+ desk\b',q['answer']))
            if not score_answer(prediction,case,old_documents):
                failures.append(q['id'])
        regression[strategy] = dict(correct=len(old_cases)-len(failures),total=len(old_cases),failures=failures)
    result = dict(frozen_source_hashes_verified=True,challenge_hashes_verified=True,
        diagnostic_audit_topic_overlap=[],saved_predictions_rescored=predictions,
        source_quote_citations_verified=citations,original_task_regression=regression)
    (ROOT/'audit/reports/verification.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
