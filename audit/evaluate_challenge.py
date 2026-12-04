"""Independent scoring: labels are passed ONLY to the scorer, never inference."""
import argparse
import hashlib
import json
import math
import platform
import re
import time
from collections import Counter
from pathlib import Path, PureWindowsPath

import numpy as np
import sklearn
from . import frozen_core

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'audit'/'challenge'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_dataset():
    manifest = json.loads((DATA/'manifest.json').read_text())
    for filename, expected in manifest['files'].items():
        if digest(DATA.joinpath(*PureWindowsPath(filename).parts)) != expected:
            raise ValueError(f'Frozen challenge changed: {filename}')


def retrieval_metrics(ids, qrels, k):
    """Independent graded implementation; zero-label queries have undefined recall."""
    if k <= 0 or any(g < 0 for g in qrels.values()):
        raise ValueError('Invalid k or relevance grade')
    relevant = {d for d, grade in qrels.items() if grade > 0}
    if not relevant:
        return {key: None for key in ('precision','recall','mrr','ndcg')}
    ranking = list(dict.fromkeys(ids))[:k]
    hit_ranks = [i for i, doc in enumerate(ranking, 1) if doc in relevant]
    dcg = sum((2**qrels.get(doc, 0)-1)/math.log2(i+1) for i, doc in enumerate(ranking, 1))
    idcg = sum((2**g-1)/math.log2(i+1) for i, g in enumerate(sorted(qrels.values(), reverse=True)[:k], 1))
    return dict(precision=len(hit_ranks)/k, recall=len(hit_ranks)/len(relevant),
                mrr=1/hit_ranks[0] if hit_ranks else 0., ndcg=dcg/idcg)


def score_answer(prediction, case, documents):
    """Strict fact/action score: supported values, exact source quotes, relevant citations.

    A nonempty irrelevant citation is insufficient. Blanket abstention cannot get credit
    on ambiguous/conflict cases. Word-for-word phrasing is not required for answers.
    """
    if prediction['action'] != case['expected_action']:
        return False
    if prediction['action'] == 'abstain':
        return not prediction['text'].strip() and not prediction.get('citations')
    citations = prediction.get('citations', [])
    if not citations:
        return False
    cited = set()
    quotes = []
    for c in citations:
        if c['doc_id'] not in documents or c['doc_id'] not in case['qrels']:
            return False
        document = documents[c['doc_id']]['text']
        if not (0 <= c['start'] < c['end'] <= len(document)):
            return False
        quote = c.get('quote', '')
        if not quote or quote not in document[c['start']:c['end']]:
            return False
        cited.add(c['doc_id'])
        quotes.append(quote)
    if not set(case['qrels']).issubset(cited):
        return False
    if prediction['action'] != 'answer':
        return bool(prediction['text'].strip())
    # Check exact set of desk facts to reject answers containing right AND wrong desks.
    desk_pattern = r'\b([A-Z][a-z]+ desk)\b'
    stated = {v.lower() for v in re.findall(desk_pattern, prediction['text'])}
    expected = {v.lower() for v in case['accepted_values']}
    return stated == expected and all(any(v in quote.lower() for quote in quotes) for v in expected)


class FrozenPipeline:
    def __init__(self, directory):
        self.index = frozen_core.Index(frozen_core.ingest(directory, section=True))

    def run(self, query, strategy):
        hits = self.index.search(query, strategy, k=5, improved=True)
        prediction = frozen_core.answer(query, hits[:3], improved=True)
        citations = []
        if prediction['citation']:
            citations = [dict(prediction['citation'], quote=prediction['text'])]
        return hits, dict(action='abstain' if prediction['abstained'] else 'answer',
                          text=prediction['text'], citations=citations)


def evaluate(version, split, repeats=9):
    verify_dataset()
    if repeats < 1:
        raise ValueError('repeats must be positive')
    directory = DATA/'documents'
    documents = {d['id']: d for p in directory.glob('*.json') for d in [json.loads(p.read_text())]}
    cases = [q for q in json.loads((DATA/'questions.json').read_text()) if q['split'] == split]
    start = time.perf_counter_ns()
    if version == 'before':
        pipeline = FrozenPipeline(directory)
    else:
        from raglab.audited import AuditedPipeline
        pipeline = AuditedPipeline(directory)
    build_ms = (time.perf_counter_ns()-start)/1e6
    rows = []
    # Round-robin strategy ordering rotates per query to reduce fixed-order bias.
    strategies = ['keyword','semantic','hybrid']
    for number, case in enumerate(cases):
        for strategy in strategies[number % 3:] + strategies[:number % 3]:
            pipeline.run(case['question'], strategy)
            timings = []
            for _ in range(repeats):
                start = time.perf_counter_ns()
                hits, prediction = pipeline.run(case['question'], strategy)
                timings.append((time.perf_counter_ns()-start)/1e6)
            ids = [c.doc_id for c, _ in hits]
            row = dict(case, strategy=strategy, prediction=prediction, retrieved=ids,
                       answer_correct=score_answer(prediction, case, documents), latency_samples_ms=timings)
            row['metrics'] = {str(k): retrieval_metrics(ids, case['qrels'], k) for k in (1,3,5)}
            if row['answer_correct']:
                row['failure'] = ''
            elif prediction['action'] != case['expected_action']:
                row['failure'] = f"action:{prediction['action']}->expected:{case['expected_action']}"
            elif not set(case['qrels']).issubset(ids[:3]):
                row['failure'] = 'insufficient_evidence_in_answer_top3'
            else:
                row['failure'] = 'wrong_fact_or_incomplete_citation'
            rows.append(row)
    summaries = []
    for strategy in strategies:
        group = [r for r in rows if r['strategy']==strategy]
        times = [t for r in group for t in r['latency_samples_ms']]
        answering = [r for r in group if r['prediction']['action']=='answer']
        answerable = [r for r in group if r['expected_action']=='answer']
        summary = dict(version=version, split=split, strategy=strategy, queries=len(group),
            answer_accuracy=float(np.mean([r['answer_correct'] for r in group])),
            answerable_accuracy=float(np.mean([r['answer_correct'] for r in answerable])),
            answer_coverage=len(answering)/len(group),
            selective_answer_accuracy=float(np.mean([r['answer_correct'] for r in answering])) if answering else None,
            unsafe_answer_rate=sum(not r['answer_correct'] for r in answering)/len(group),
            latency_p50_ms=float(np.percentile(times,50)), latency_p95_ms=float(np.percentile(times,95)),
            build_ms=build_ms, api_calls=0, api_cost_usd=0,
            categories={c:dict(n=sum(r['category']==c for r in group),
                              accuracy=float(np.mean([r['answer_correct'] for r in group if r['category']==c])))
                        for c in sorted({r['category'] for r in group})},
            failure_counts=dict(Counter(r['failure'] for r in group if r['failure'])))
        summary['metrics'] = {}
        for k in ('1','3','5'):
            summary['metrics'][k] = {name:float(np.mean([r['metrics'][k][name] for r in group
                                                       if r['metrics'][k][name] is not None]))
                                     for name in ('precision','recall','mrr','ndcg')}
        summaries.append(summary)
    folder = ROOT/'audit'/'reports'/version/split
    folder.mkdir(parents=True, exist_ok=True)
    (folder/'details.json').write_text(json.dumps(rows, indent=2))
    (folder/'summary.json').write_text(json.dumps(summaries, indent=2))
    code = ROOT/('audit/frozen_core.py' if version=='before' else 'raglab/audited.py')
    manifest = dict(version=version, split=split, repeats=repeats, retrieval_k=[1,3,5],
        answer_context_k=3, source_hash=digest(code), evaluator_hash=digest(Path(__file__)),
        challenge_manifest_hash=digest(DATA/'manifest.json'), python=platform.python_version(),
        numpy=np.__version__, sklearn=sklearn.__version__, platform=platform.platform(),
        abstain_only_accuracy=sum(q['expected_action']=='abstain' for q in cases)/len(cases),
        retrieval_metric_denominator=sum(bool(q['qrels']) for q in cases), seed=42,
        timing='Warm retrieval top5 + decision over top3; 9 repeats by default. Single process, not throughput. Build excluded.',
        cost='Zero API cost; hardware and engineering unpriced.')
    (folder/'manifest.json').write_text(json.dumps(manifest, indent=2))
    for s in summaries:
        print(version, split, s['strategy'], 'accuracy', round(s['answer_accuracy'],3),
              'recall@3', round(s['metrics']['3']['recall'],3), 'p50_ms',round(s['latency_p50_ms'],3))
    return summaries


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--version', choices=['before','after'], required=True)
    parser.add_argument('--split', choices=['diagnostic','audit'], required=True)
    parser.add_argument('--repeats', type=int, default=9)
    args = parser.parse_args()
    evaluate(args.version, args.split, args.repeats)
