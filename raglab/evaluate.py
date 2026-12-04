import csv
import hashlib
import json
import math
import platform
import time
from collections import Counter
from pathlib import Path

import numpy as np
import sklearn

from .core import Index, answer, ingest, tokens


def metrics(retrieved, qrels, k=3):
    if k < 1:
        raise ValueError('k must be positive')
    ids = list(dict.fromkeys(retrieved))[:k]
    relevant = {d for d, grade in qrels.items() if grade > 0}
    if not relevant:
        return {name: None for name in ('precision', 'recall', 'mrr', 'ndcg')}
    hits = [int(d in relevant) for d in ids]
    dcg = sum((2**qrels.get(d, 0)-1)/math.log2(i+2) for i, d in enumerate(ids))
    ideal = sum((2**g-1)/math.log2(i+2) for i, g in enumerate(sorted(qrels.values(), reverse=True)[:k]))
    return dict(precision=sum(hits)/k, recall=sum(hits)/len(relevant),
                mrr=next((1/(i+1) for i, hit in enumerate(hits) if hit), 0), ndcg=dcg/ideal)


def f1(prediction, truth):
    p, t = Counter(tokens(prediction)), Counter(tokens(truth))
    if not p or not t:
        return float(p == t)
    overlap = sum((p & t).values())
    return 2*overlap/(sum(p.values())+sum(t.values()))


def evaluate(root: Path, label='baseline', improved=False, split='dev', repeats=7, variant=None):
    if repeats < 1:
        raise ValueError('repeats must be positive')
    variant = variant or ('full' if improved else 'baseline')
    if variant not in ('baseline', 'sections', 'scoped', 'reranked', 'full'):
        raise ValueError(f'Unknown variant: {variant}')
    options = dict(improved=variant in ('scoped','reranked','full'),
                   rerank=variant in ('reranked','full'), guard=variant == 'full')
    start = time.perf_counter()
    chunks = ingest(root/'data'/'documents', section=variant != 'baseline')
    index = Index(chunks)
    build_ms = (time.perf_counter()-start)*1000
    questions = [q for q in json.loads((root/'data'/'evaluation.json').read_text()) if q['split'] == split]
    if not questions:
        raise ValueError(f'No questions for split {split}')
    rows, summaries = [], []
    for strategy in ('keyword', 'semantic', 'hybrid'):
        for question in questions:
            query = question['question']
            index.search(query, strategy, **options)  # untimed warm-up
            times = []
            for _ in range(repeats):
                start = time.perf_counter_ns()
                hits = index.search(query, strategy, **options)
                prediction = answer(query, hits, improved=options['rerank'])
                times.append((time.perf_counter_ns()-start)/1e6)
            retrieved = [c.doc_id for c, _ in hits]
            row = dict(id=question['id'], strategy=strategy, category=question['category'],
                question=query, truth=question['answer'], qrels=question['qrels'], retrieved=retrieved,
                prediction=prediction, **metrics(retrieved, question['qrels']),
                answer_exact=float(prediction['text'].lower() == question['answer'].lower()),
                answer_f1=f1(prediction['text'], question['answer']),
                latency_ms=float(np.median(times)), latency_samples_ms=times,
                context_tokens=sum(len(tokens(c.text)) for c, _ in hits))
            if not question['qrels']:
                row['failure'] = '' if prediction['abstained'] else 'unsupported_answer'
            elif not retrieved or retrieved[0] not in question['qrels']:
                row['failure'] = 'wrong_top_document' if row['recall'] else 'retrieval_miss'
            else:
                row['failure'] = '' if row['answer_exact'] else 'evidence_or_sentence_selection'
            rows.append(row)
        group = [r for r in rows if r['strategy'] == strategy]
        summary = dict(strategy=strategy, split=split, queries=len(group), build_ms=build_ms,
                       api_cost_usd=0.0, api_calls=0,
                       context_tokens_mean=float(np.mean([r['context_tokens'] for r in group])))
        for name in ('precision', 'recall', 'mrr', 'ndcg', 'answer_exact', 'answer_f1'):
            summary[name] = float(np.mean([r[name] for r in group if r[name] is not None]))
        latency = [v for r in group for v in r['latency_samples_ms']]
        summary.update(latency_p50_ms=float(np.percentile(latency, 50)),
                       latency_p95_ms=float(np.percentile(latency, 95)),
                       failures=sum(bool(r['failure']) for r in group))
        summaries.append(summary)
    report_dir = root/'reports'/label/split
    report_dir.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256()
    for path in sorted((root/'data').rglob('*')):
        if path.is_file():
            fingerprint.update(path.relative_to(root).as_posix().encode())
            fingerprint.update(path.read_bytes())
    manifest = dict(label=label, variant=variant, improved=improved, split=split, k=3, repeats=repeats,
        documents=len({c.doc_id for c in chunks}), chunks=len(chunks),
        python=platform.python_version(), numpy=np.__version__, sklearn=sklearn.__version__,
        platform=platform.platform(), data_sha256=fingerprint.hexdigest(), seed=42,
        cost_note='No paid APIs. Hardware, energy and developer time are not priced. Context tokens are regex word proxies, not model tokenizer counts.')
    (report_dir/'manifest.json').write_text(json.dumps(manifest, indent=2))
    (report_dir/'details.json').write_text(json.dumps(rows, indent=2))
    (report_dir/'summary.json').write_text(json.dumps(summaries, indent=2))
    with (report_dir/'summary.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    lines = [f'# {label}: {split}', '',
        '| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |',
        '|---|---:|---:|---:|---:|---:|---:|---:|']
    for s in summaries:
        lines.append('| '+s['strategy']+' | '+' | '.join(f'{s[n]:.3f}' for n in
            ('precision','recall','mrr','ndcg','answer_exact','latency_p50_ms','latency_p95_ms'))+' |')
    lines += ['', 'Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.',
        'Each answerable query has one relevant document, so maximum P@3 is 1/3.',
        'Latency includes retrieval and extractive answering, excludes index construction; warm local runs.',
        'API cost is $0; this is not a claim of zero total operating cost.', '', '## Individual failures', '']
    for row in rows:
        if row['failure']:
            lines += [f"### {row['id']} / {row['strategy']} / {row['failure']}",
                f"Question: {row['question']}", '', f"Expected: {row['truth'] or '[abstain]'}", '',
                f"Actual: {row['prediction']['text'] or '[abstain]'}", '',
                f"Retrieved: {', '.join(row['retrieved'])}", '']
    (report_dir/'report.md').write_text('\n'.join(lines), encoding='utf-8')
    return summaries
