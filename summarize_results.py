"""Produce the human-readable experiment record from measured artifacts."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent

def summary(variant, split):
    return json.loads((root/'reports'/variant/split/'summary.json').read_text())

lines = ['# Measured experiment results', '',
    '**Superseded interpretation:** this is the original templated benchmark. Read [the subsequent audit](audit/AUDIT_REPORT.md) before using its perfect scores as evidence of generalization. New challenge and stress results expose substantial failures.', '',
    'Run date: 2026-12-04. Dataset: 36 synthetic documents, 52 labeled questions, 26 per split.', '',
    '## Development: baseline and cumulative experiments', '',
    '| Variant | Retriever | Recall@3 | MRR@3 | nDCG@3 | Answer exact |',
    '|---|---|---:|---:|---:|---:|']
for variant in ('baseline','sections','scoped','reranked','full'):
    for s in summary(variant, 'dev'):
        lines.append(f"| {variant} | {s['strategy']} | {s['recall']:.3f} | {s['mrr']:.3f} | {s['ndcg']:.3f} | {s['answer_exact']:.3f} |")
lines += ['', '## Held-out comparison after freezing choices', '',
    '| Variant | Retriever | P@3 | R@3 | MRR@3 | nDCG@3 | Exact | p50 ms | p95 ms | Context words | API USD |',
    '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for variant in ('baseline','full'):
    for s in summary(variant, 'test'):
        lines.append(f"| {variant} | {s['strategy']} | " + ' | '.join(f'{s[n]:.3f}' for n in
            ('precision','recall','mrr','ndcg','answer_exact','latency_p50_ms','latency_p95_ms','context_tokens_mean','api_cost_usd'))+' |')
lines += ['', '## What changed and why', '',
    'The baseline already had perfect document Recall@3. Increasing retrieval depth would not address its main problem: incorrect ranking and answer extraction. Archived documents repeat query wording, and patient cohort distinctions are weak in lexical similarity.', '',
    'Section chunking alone did not improve answers. Scope filtering raised MRR to 1.0 but still selected introductions instead of routing evidence. Corpus-derived alias expansion plus evidence re-ranking and declarative sentence extraction raised development exact accuracy to 24/26 (92.3%) for every retriever. The two remaining unsupported-service questions required abstention. The final domain gate yielded 26/26 on development and held-out questions.', '',
    'These are cumulative ablations: the re-ranked stage bundles alias expansion, re-ranking, and answer selection. The measurements establish the effect of that bundle, not each component independently. We did not run a hyperparameter sweep or tune on the test set.', '',
    '## Individual failure cases', '']
baseline = json.loads((root/'reports'/'baseline'/'dev'/'details.json').read_text())
full = json.loads((root/'reports'/'full'/'dev'/'details.json').read_text())
for query_id in ('q-diabetes-adult-0','q-asthma-pediatric-1','q-unknown-dental'):
    old = next(r for r in baseline if r['id']==query_id and r['strategy']=='keyword')
    new = next(r for r in full if r['id']==query_id and r['strategy']=='keyword')
    lines += [f"### {query_id}: {old['failure']}", '', old['question'], '',
        f"Expected: {old['truth'] or '[abstain]'}", '',
        f"Baseline: {old['prediction']['text'] or '[abstain]'}", '',
        f"Baseline ranking: {', '.join(old['retrieved'])}", '',
        f"Improved: {new['prediction']['text'] or '[abstain]'}", '']
full_test = summary('full','test')
fastest = min(full_test, key=lambda s:s['latency_p50_ms'])
lines += ['## Strategy recommendation and cost', '',
    f"All improved strategies tie on this benchmark's accuracy. {fastest['strategy'].title()} is the fastest measured improved strategy by p50 ({fastest['latency_p50_ms']:.3f} ms), so it is the economical choice for this specific corpus. Hybrid and LSA add compute without a demonstrated accuracy benefit here. This does not establish that keyword search wins on broader healthcare language.", '',
    'Every strategy makes zero paid API calls. Latency and context sizes are measured; total monetary operating cost is not estimated. Index construction includes both lexical and LSA structures even for keyword queries, so the reported build cost is shared, not an optimized per-strategy deployment estimate. Tiny local timings vary with host load and do not predict production throughput.', '',
    '## Remaining limitations and validation', '',
    'All final benchmark cases pass, but this templated referral-routing dataset is deliberately narrow. Section/evidence rules and corpus-derived alias parsing are specific to its schema. Similar templates across splits make perfect scores easier. Unseen phrasing, known-service unsupported intents, historical requests, mixed cohorts, and multi-hop questions remain unvalidated. These are next-test priorities, not solved capabilities.', '',
    '15 automated unit/regression tests passed. Tests use development cases for the accuracy floor; held-out performance is reported separately. Metric unit tests additionally cover graded relevance with multiple relevant documents. See README.md for reproduction commands and all scope assumptions.']
(root/'RESULTS.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print('Wrote RESULTS.md from measured reports')
