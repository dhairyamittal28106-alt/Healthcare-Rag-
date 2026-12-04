"""Render audit conclusions and every failure from preserved experiment artifacts."""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT/'audit'


def read(path):
    return json.loads((AUDIT/path).read_text())


def wilson(correct, total):
    p, z = correct/total, 1.96
    center = (p+z*z/(2*total))/(1+z*z/total)
    radius = z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/(1+z*z/total)
    return f'{center-radius:.1%}–{center+radius:.1%}'


def main():
    checks = read('reports/original_checks.json')
    rows = [s for split in ('diagnostic','audit') for version in ('before','after')
            for s in read(f'reports/{version}/{split}/summary.json')]
    stress = read('reports/stress/summary.json')
    main_after = next(s for s in rows if s['split']=='audit' and s['version']=='after' and s['strategy']=='keyword')
    lines = ['# Healthcare RAG evaluation audit', '',
        'Audit date: 2026-12-04. The original 100% result is reproducible on its narrow template task, but it is not evidence of general healthcare QA capability. The frozen original pipeline scores only 20% on the new 20-question audit split, with zero correct substantive answers. The revision reaches 95% on that split, yet only 30.8% on 13 additional adversarial probes. Do not present 95% as a generalization claim.', '',
        '## Data leakage check', '',
        f"Exact question overlap: **{checks['exact_query_overlap']}**. Relevant document ID overlap: **{len(checks['relevant_document_id_overlap'])}**. Changing every answer label and qrel leaves inference predictions unchanged. Replacing a desk name only in the corpus changes the answer from `{checks['original_answer']}` to `{checks['counterfactual_source_answer']}`. No original desk names occur in inference code. These checks found no direct gold-answer lookup; they do not prove that prior development never consulted test results.", '',
        'Indexing the test-topic documents and fitting unsupervised LSA on the retrieval corpus is expected in this transductive retrieval setting. It is not, by itself, evaluation-label leakage. Metadata is available at inference and functions as a very strong routing signal. A deployment with unreliable or missing metadata would behave differently.', '',
        'Original report manifests lack source hashes and there is no committed tuning history. The earlier statement that test data was untouched cannot be independently reconstructed from final files. This audit snapshots original inference and records source, scorer, dataset, and revision hashes.', '',
        '## Development/test overlap and overfitting check', '',
        f"After substituting service/cohort/desk slots, **{checks['test_queries_with_development_template']}/{checks['test_query_count']}** test questions match development templates, **{checks['answerable_test_answers_with_development_template']}/{checks['answerable_test_count']}** answerable test answers match development templates, and **{checks['test_relevant_documents_with_development_template']}/{checks['test_relevant_document_count']}** relevant test documents match development document templates. Slot normalization is deliberately explicit in `check_original.py`; it measures shared structure, not literal duplication.", '',
        'Each original answerable query has a single relevant document and the same routing sentence format. Unanswerable questions use services absent from the corpus, so a service-name gate solves them. Topic-disjoint splitting still tests the same generator grammar. There are no conflicting current policies, ambiguous cohorts, missing fields for recognized services, multi-source answers, or plausible non-policy distractors.', '',
        '## Hardcoded-answer and scoring check', '',
        'There is no discovered hardcoded destination table in inference. There **is** template-specific logic: alias extraction expects `This fictional ... service handles ...`; re-ranking rewards `must go to`; answer extraction selects that same phrase. The generator inserts the exact gold sentence into the source. This explains why exact-string matching became easy. The source and labels share one generator, so annotation errors and diversity gaps are correlated.', '',
        'Original metric formulas were checked against hand-computed graded examples. Precision uses a fixed K denominator and document deduplication; one relevant document limits original P@3 to 1/3. Retrieval metrics exclude no-relevance questions, which can hide false-positive retrieval unless refusal behavior is measured separately. Token F1 drops stopwords (including some negation) and rewards shared boilerplate; it should not serve as a correctness metric for these claims.', '',
        '## Independent challenge protocol', '',
        '24 separately authored documents and 40 questions were frozen before revision: 20 diagnostic questions and 20 final audit questions using disjoint service topics. The source prose is independent of the old generator and includes current/archived documents, same-scope conflicts, campus and cohort ambiguity, exceptions, missing fields, aliases, and irrelevant catering, purchasing, parking, billing, training, and IT content. The two splits intentionally share failure categories. This is independent of the old templates, but **not** an externally authored or blinded validation: the same author created both splits and could see them.', '',
        'Two new documents retain a legacy introduction sentence as compatibility controls; the remaining source prose uses other formats. The original full pipeline was copied to `frozen_core.py`. Only diagnostic outputs guided one revision; code/scorer/data hashes were recorded before final audit scoring. An additional 13 stress probes were authored after freezing to challenge the optimistic category-matched result. These probes are explicitly exploratory and unblinded; no fixes were made in response. Do not pool their score with the final audit score.', '',
        '## Evaluation definitions', '',
        'Both versions use the same corpus and scorer. Retrieval is measured at K=1,3,5 with unique document IDs, fixed-K precision, macro recall, truncated MRR, and nDCG using gain `2^grade-1` and log2 discount. The challenge has one or two grade-2 relevant documents; metric unit tests additionally cover unequal grades. 18/20 audit queries have qrels; two with no relevant evidence are excluded from retrieval averages. For missing-information queries with a relevant source, qrels identify the source documenting that information gap.', '',
        'Answers use at most the top three retrieved documents. **Answer accuracy** means correct action (`answer`, `clarify`, `conflict`, `abstain`) plus supported desk values and valid source-quote citations. Substantive answers must state exactly the accepted desk-value set and cite all required supporting documents. Conflict/clarification responses must cite both relevant sources. Plain abstention cannot receive credit for clarification/conflict. This is not old exact-sentence accuracy, an LLM judge, or clinical factuality assessment. The finite desk parser and action-based scoring remain narrow; explanatory prose quality is not fully assessed.', '',
        'An always-abstain system scores 20% on the main audit and 23.1% on stress probes. Separate substantive-answer accuracy, answer coverage and wrong-assertion rate prevent a refusal-heavy system from appearing useful. `unsafe_answer_rate` in artifacts means an incorrect substantive answer per all queries; it is not a clinical harm estimate.', '',
        'Latency measures warm top-5 retrieval plus top-3 answer decision, excludes index construction, and uses sequential single-process runs. Final audit uses 31 repetitions per question; diagnostic/stress use nine. Each query rotates strategy order in the main benchmark. These observations are not throughput or concurrency measurements. Early refusals make the original pipeline appear fast. All variants cost $0 in paid API calls; hardware, energy, and engineering cost are unpriced.', '',
        '## Measured before/after results', '',
        '| Split | Version | Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer accuracy | p50 ms | p95 ms |',
        '|---|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for s in rows:
        m = s['metrics']['3']
        lines.append(f"| {s['split']} | {s['version']} | {s['strategy']} | {m['precision']:.3f} | {m['recall']:.3f} | {m['mrr']:.3f} | {m['ndcg']:.3f} | {s['answer_accuracy']:.1%} | {s['latency_p50_ms']:.3f} | {s['latency_p95_ms']:.3f} |")
    lines += ['', '### Final audit: sensitivity to retrieval K', '',
        '| Version | Strategy | K | Precision | Recall | MRR | nDCG |',
        '|---|---|---:|---:|---:|---:|---:|']
    for s in [r for r in rows if r['split']=='audit']:
        for k,m in s['metrics'].items():
            lines.append(f"| {s['version']} | {s['strategy']} | {k} | {m['precision']:.3f} | {m['recall']:.3f} | {m['mrr']:.3f} | {m['ndcg']:.3f} |")
    lines += ['', '### Substantive answers and refusal behavior', '',
        '| Version | Strategy | Answerable cases correct | Answer coverage | Accuracy when answering | Wrong assertions / all questions |',
        '|---|---|---:|---:|---:|---:|']
    for s in [r for r in rows if r['split']=='audit']:
        selective = 'n/a' if s['selective_answer_accuracy'] is None else f"{s['selective_answer_accuracy']:.1%}"
        lines.append(f"| {s['version']} | {s['strategy']} | {s['answerable_accuracy']:.1%} | {s['answer_coverage']:.1%} | {selective} | {s['unsafe_answer_rate']:.1%} |")
    lines += ['', f"The revision gets 19/20 audit cases correct, including 10/11 substantive-answer cases. An illustrative 95% Wilson interval for 19/20 is {wilson(19,20)}; for 4/13 stress successes it is {wilson(4,13)}. These intervals assume independent samples, whereas questions share services/documents; they are not population-valid confidence bounds. With only 1–4 questions in many categories, percentages are unstable.", '',
        '## Justified revision and engineering tradeoffs', '',
        '- Read service aliases from source metadata and canonical topics, retaining the legacy prose parser only for compatibility. This removes dependence on one introduction sentence, but still depends on curated aliases.',
        '- Normalize a small set of patient-group expressions and use explicit campus/year context. These address diagnostic scope and historical failures without naming services, desk answers, or query IDs in inference.',
        '- Re-rank explicit referral-routing assertions rather than any `must go to` phrase. Catering and purchasing instructions no longer qualify merely because they name a desk.',
        '- Inspect up to three sources; request missing cohort/campus information and report unresolved conflicting destinations instead of arbitrarily selecting the first document.',
        '- Return unsupported-intent refusals and avoid multi-service synthesis. Distinguish supported extraction from an empty answer. The decision rules remain brittle, as the stress cases demonstrate.', '',
        'This is one bundled revision, not a controlled ablation of each component. Its measured improvement cannot be causally assigned to individual rules. The earlier baseline is preserved and remains runnable. The new engine is opt-in (`python -m audit.ask`); it does not silently replace the original CLI.', '',
        '## Post-freeze stress results: residual failures are material', '',
        '| Version | Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Accuracy | Wrong assertions | p50 ms | p95 ms |',
        '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for s in stress:
        m=s['metrics']['3']
        lines.append(f"| {s['version']} | {s['strategy']} | {m['precision']:.3f} | {m['recall']:.3f} | {m['mrr']:.3f} | {m['ndcg']:.3f} | {s['answer_accuracy']:.1%} | {s['unsafe_answer_rate']:.1%} | {s['latency_p50_ms']:.3f} | {s['latency_p95_ms']:.3f} |")
    lines += ['', 'Improved keyword retrieval reaches Recall@3=1.0 on stress probes while answer accuracy is 4/13. Increasing retrieval depth does not solve these errors. Two unsupported-intent questions receive an incorrect substantive answer. The high main-split score reflects success on recognized categories, not robust language understanding.', '',
        '## Individual failure analysis', '',
        'Complete per-query predictions, qrels, rankings, citations, timing samples and metrics are in `reports/**/details.json`. `FAILURES.md` renders **every incorrect run**. Key examples:', '',
        '| Case | Observation | Diagnosis | Status |',
        '|---|---|---|---|',
        '| D02 | Original picks Orange lunch-order desk for an adult sleep referral | Phrase reward confuses non-referral instructions with evidence | Fixed on main challenge by assertion filtering |',
        '| D07 / H07 | Original refuses or picks one destination where current policies conflict | Single-source selection cannot establish consensus | Revision cites both sources and reports conflict |',
        '| H14 | Revision abstains on vestibular plus infusion destinations | Multi-service scope and evidence composition unsupported | Intentionally unresolved; counted incorrect |',
        '| S01 | 16-year-old interpreted as missing cohort | No age-to-cohort interpretation | Unresolved |',
        '| S02 | “adult, not pediatric” produces clarification | Token-set cohort detection ignores negation | Unresolved |',
        '| S04 / S10 | Medicine/form-location questions receive Indigo routing answer | Positive intent keywords are insufficient to establish intent | Unresolved wrong assertions |',
        '| S06 | Transferred sleep referral refused despite general sleep routing | Exception trigger is overgeneralized across services | Unresolved |',
        '| S08 | Explicit request for both cohorts produces clarification | Multi-answer request mistaken for ambiguous scope | Unresolved |',
        '| S11 | Relevant balance-clinic document retrieved but system abstains | Alias gate rejects valid unseen paraphrase | Unresolved |',
        '| S12 | “south site” produces campus clarification | Location normalization only understands canonical campus phrasing | Unresolved |',
        '| S13 | Allergy disagreement request refused | Routing intent parser demands explicit referral wording | Unresolved |', '',
        '## Limitations and next experiments', '',
        'The data and labels are synthetic, manually authored by the same agent, and not independently adjudicated. Splits reuse categories and similar task structures. Desk-valued extraction remains much simpler than multi-hop healthcare documents. Metadata quality, OCR/PDF extraction, long documents, access controls, contradictory authority/dates, real abbreviations, clinical reasoning, and deployment load are untested. Relevance judgments are document-level, not sentence-level. The scorer verifies quoted spans but not full semantic entailment, and it is specialized to desk destinations.', '',
        'No further tuning was performed after final audit or stress results. Before promoting this engine, obtain independently authored documents and labels; create a fresh sealed test set; evaluate negation, intents, age/site scope and multi-source entailment; measure incorrect assertions separately from safe refusals; and compare neural embeddings/cross-encoders under the same budget. Do not keep modifying this audit set until it turns green. The 29 passing tests protect implemented invariants, not general correctness.', '',
        '## Artifact and regression verification', '',
        'All 29 automated tests passed. Artifact verification independently re-scored 318 saved predictions, checked 210 source-quote citations, verified unchanged frozen source/data hashes, and confirmed no diagnostic/audit service-topic overlap. The revised engine retains 52/52 correct original-task answers for every strategy; this is a regression check on an already consumed benchmark, not new validation. See `reports/verification.json` for the machine-readable checks.', '',
        '## Reproduction and artifacts', '',
        'Run commands from `D:\\Desktop\\healthcare-rag-lab` using the existing Python environment or the README virtual environment:', '',
        '```powershell',
        'python -m audit.check_original',
        'python -m audit.evaluate_challenge --version before --split diagnostic',
        'python -m audit.evaluate_challenge --version after --split diagnostic',
        'python -m audit.evaluate_challenge --version before --split audit --repeats 31',
        'python -m audit.evaluate_challenge --version after --split audit --repeats 31',
        'python -m audit.stress_probes',
        'python -m audit.verify_artifacts',
        'python -m audit.write_report',
        'python -m unittest discover -s tests -v',
        'python -m audit.ask "Where should an adult nutrition referral go?"',
        '```', '',
        'Challenge files are already generated and frozen; `make_challenge` refuses to overwrite them. Main evaluator verifies their hashes. Rerunning a benchmark overwrites that version/split report, so copy the report directory before a new experiment. JSON summaries preserve full precision. `metrics.csv` provides flattened K=1,3,5 comparisons. Hash manifests and the frozen original source permit checks of which code/data were used.']
    (AUDIT/'AUDIT_REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    failures = ['# Every incorrect challenge run', '', 'No cases are omitted because their failure was inconvenient.', '']
    details = [(f'{version}/{split}',read(f'reports/{version}/{split}/details.json'))
               for split in ('diagnostic','audit') for version in ('before','after')]
    details.append(('stress',read('reports/stress/details.json')))
    for stage, runs in details:
        for r in runs:
            if r['answer_correct']:
                continue
            p=r['prediction']
            failures += [f"## {stage} {r.get('version','')} {r['strategy']} {r['id']}", '',
                f"Question: {r['question']}", '',
                f"Expected: {r['expected_action']}; facts: {', '.join(r['accepted_values']) or '[none]'}; evidence: {', '.join(r['qrels']) or '[none]'}", '',
                f"Actual: {p['action']}; {p['text'] or '[empty]'}", '',
                f"Reason: {p.get('reason', '[not supplied]')}", '',
                f"Ranking: {', '.join(r['retrieved']) or '[empty]'}", '']
    (AUDIT/'FAILURES.md').write_text('\n'.join(failures),encoding='utf-8')
    flat = []
    for s in rows + [dict(s,split='stress') for s in stress]:
        for k, m in s['metrics'].items():
            flat.append(dict(split=s['split'],version=s['version'],strategy=s['strategy'],k=k,**m,
                answer_accuracy=s['answer_accuracy'],latency_p50_ms=s['latency_p50_ms'],latency_p95_ms=s['latency_p95_ms']))
    with (AUDIT/'metrics.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(flat[0]))
        writer.writeheader()
        writer.writerows(flat)
    print('Wrote audit/AUDIT_REPORT.md, audit/FAILURES.md, audit/metrics.csv')


if __name__ == '__main__':
    main()
