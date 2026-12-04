# Measured experiment results

**Superseded interpretation:** this is the original templated benchmark. Read [the subsequent audit](audit/AUDIT_REPORT.md) before using its perfect scores as evidence of generalization. New challenge and stress results expose substantial failures.

Run date: 2026-12-04. Dataset: 36 synthetic documents, 52 labeled questions, 26 per split.

## Development: baseline and cumulative experiments

| Variant | Retriever | Recall@3 | MRR@3 | nDCG@3 | Answer exact |
|---|---|---:|---:|---:|---:|
| baseline | keyword | 1.000 | 0.604 | 0.708 | 0.000 |
| baseline | semantic | 1.000 | 0.618 | 0.718 | 0.231 |
| baseline | hybrid | 1.000 | 0.493 | 0.625 | 0.000 |
| sections | keyword | 0.750 | 0.500 | 0.565 | 0.000 |
| sections | semantic | 1.000 | 0.625 | 0.721 | 0.000 |
| sections | hybrid | 0.750 | 0.500 | 0.563 | 0.000 |
| scoped | keyword | 1.000 | 1.000 | 1.000 | 0.462 |
| scoped | semantic | 1.000 | 1.000 | 1.000 | 0.000 |
| scoped | hybrid | 1.000 | 1.000 | 1.000 | 0.231 |
| reranked | keyword | 1.000 | 1.000 | 1.000 | 0.923 |
| reranked | semantic | 1.000 | 1.000 | 1.000 | 0.923 |
| reranked | hybrid | 1.000 | 1.000 | 1.000 | 0.923 |
| full | keyword | 1.000 | 1.000 | 1.000 | 1.000 |
| full | semantic | 1.000 | 1.000 | 1.000 | 1.000 |
| full | hybrid | 1.000 | 1.000 | 1.000 | 1.000 |

## Held-out comparison after freezing choices

| Variant | Retriever | P@3 | R@3 | MRR@3 | nDCG@3 | Exact | p50 ms | p95 ms | Context words | API USD |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline | keyword | 0.333 | 1.000 | 0.625 | 0.723 | 0.000 | 0.235 | 0.506 | 113.769 | 0.000 |
| baseline | semantic | 0.333 | 1.000 | 0.625 | 0.723 | 0.231 | 1.632 | 2.598 | 113.769 | 0.000 |
| baseline | hybrid | 0.333 | 1.000 | 0.500 | 0.631 | 0.000 | 2.551 | 4.608 | 113.769 | 0.000 |
| full | keyword | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 0.418 | 0.753 | 13.846 | 0.000 |
| full | semantic | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 1.779 | 3.526 | 13.846 | 0.000 |
| full | hybrid | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 1.683 | 3.635 | 13.846 | 0.000 |

## What changed and why

The baseline already had perfect document Recall@3. Increasing retrieval depth would not address its main problem: incorrect ranking and answer extraction. Archived documents repeat query wording, and patient cohort distinctions are weak in lexical similarity.

Section chunking alone did not improve answers. Scope filtering raised MRR to 1.0 but still selected introductions instead of routing evidence. Corpus-derived alias expansion plus evidence re-ranking and declarative sentence extraction raised development exact accuracy to 24/26 (92.3%) for every retriever. The two remaining unsupported-service questions required abstention. The final domain gate yielded 26/26 on development and held-out questions.

These are cumulative ablations: the re-ranked stage bundles alias expansion, re-ranking, and answer selection. The measurements establish the effect of that bundle, not each component independently. We did not run a hyperparameter sweep or tune on the test set.

## Individual failure cases

### q-diabetes-adult-0: wrong_top_document

Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Baseline: Which desk receives the adult diabetes referral?

Baseline ranking: diabetes-archived, diabetes-adult, diabetes-pediatric

Improved: The adult diabetes referral must go to the Grove desk.

### q-asthma-pediatric-1: evidence_or_sentence_selection

Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Baseline: This fictional asthma service handles breathing review.

Baseline ranking: asthma-pediatric, asthma-archived, asthma-adult

Improved: The pediatric asthma referral must go to the Lake desk.

### q-unknown-dental: unsupported_answer

Which desk receives the adult dental referral?

Expected: [abstain]

Baseline: Which desk receives the adult asthma referral?

Baseline ranking: asthma-archived, audiology-archived, cardiology-archived

Improved: [abstain]

## Strategy recommendation and cost

All improved strategies tie on this benchmark's accuracy. Keyword is the fastest measured improved strategy by p50 (0.418 ms), so it is the economical choice for this specific corpus. Hybrid and LSA add compute without a demonstrated accuracy benefit here. This does not establish that keyword search wins on broader healthcare language.

Every strategy makes zero paid API calls. Latency and context sizes are measured; total monetary operating cost is not estimated. Index construction includes both lexical and LSA structures even for keyword queries, so the reported build cost is shared, not an optimized per-strategy deployment estimate. Tiny local timings vary with host load and do not predict production throughput.

## Remaining limitations and validation

All final benchmark cases pass, but this templated referral-routing dataset is deliberately narrow. Section/evidence rules and corpus-derived alias parsing are specific to its schema. Similar templates across splits make perfect scores easier. Unseen phrasing, known-service unsupported intents, historical requests, mixed cohorts, and multi-hop questions remain unvalidated. These are next-test priorities, not solved capabilities.

15 automated unit/regression tests passed. Tests use development cases for the accuracy floor; held-out performance is reported separately. Metric unit tests additionally cover graded relevance with multiple relevant documents. See README.md for reproduction commands and all scope assumptions.
