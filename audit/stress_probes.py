"""Exploratory adversarial probes authored AFTER revision freeze; never used for tuning.

These are not a blinded holdout. They probe limits missed by the matched category split.
"""
import hashlib
import json
import time
from pathlib import Path
import numpy as np

from audit.evaluate_challenge import DATA, ROOT, FrozenPipeline, retrieval_metrics, score_answer
from raglab.audited import AuditedPipeline

PROBES = [
 ('S01','implicit_age',"Where should a 16-year-old's sleep referral go?",'answer',['sleep-child'],['Willow desk']),
 ('S02','negated_scope','Where do sleep referrals go for an adult, not a pediatric patient?','answer',['sleep-adult'],['Indigo desk']),
 ('S03','irrelevant_context','Where do adult sleep referrals go if clinic computers are in sleep mode?','answer',['sleep-adult'],['Indigo desk']),
 ('S04','unsupported_intent','What medication should I take before going to the sleep referral desk as an adult?','abstain',[],[]),
 ('S05','ambiguous','For an adult with no campus specified, where should infusion referrals go?','clarify',['infusion-north','infusion-south'],[]),
 ('S06','unwarranted_exception','The adult sleep referral is not new; it is transferred. Which desk receives it?','answer',['sleep-adult'],['Indigo desk']),
 ('S07','missing_date','Where did adult vestibular referrals go in 2021?','abstain',[],[]),
 ('S08','multi_cohort','Tell me the destination for pediatric sleep referrals and adult sleep referrals.','answer',['sleep-child','sleep-adult'],['Willow desk','Indigo desk']),
 ('S09','syntax','At East campus, an adult needs a pain referral; where do I send it?','answer',['pain-east'],['Flint desk']),
 ('S10','unsupported_intent','Where can an adult obtain a referral form for the sleep service?','abstain',['sleep-adult'],[]),
 ('S11','unseen_alias','Where should a referral to the clinic for balance problems go for a child?','answer',['vest-child'],['Juniper desk']),
 ('S12','site_paraphrase','At the south site, where should an adult infusion referral go?','answer',['infusion-south'],['Ruby desk']),
 ('S13','implicit_intent','Could you explain why two allergy notices name different desks?','conflict',['allergy-a','allergy-b'],[]),
]


def main():
    cases = [dict(id=i, category=c, question=q, expected_action=a, qrels={d:2 for d in docs},accepted_values=values)
             for i,c,q,a,docs,values in PROBES]
    target = ROOT/'audit'/'stress_questions.json'
    encoded = json.dumps(cases, indent=2)
    if target.exists() and target.read_text() != encoded:
        raise ValueError('Stress dataset already exists with different contents')
    target.write_text(encoded)
    documents = {d['id']: d for p in (DATA/'documents').glob('*.json') for d in [json.loads(p.read_text())]}
    rows, summaries = [], []
    for version, cls in [('before',FrozenPipeline),('after',AuditedPipeline)]:
        pipeline = cls(DATA/'documents')
        for strategy in ('keyword','semantic','hybrid'):
            group = []
            for case in cases:
                pipeline.run(case['question'],strategy)
                times = []
                for _ in range(9):
                    start = time.perf_counter_ns()
                    hits, prediction = pipeline.run(case['question'],strategy)
                    times.append((time.perf_counter_ns()-start)/1e6)
                row = dict(case,version=version,strategy=strategy,prediction=prediction,
                           retrieved=[c.doc_id for c,_ in hits],latency_samples_ms=times,
                           answer_correct=score_answer(prediction,case,documents))
                row['metrics'] = {str(k):retrieval_metrics(row['retrieved'],case['qrels'],k) for k in (1,3,5)}
                group.append(row)
            rows.extend(group)
            summaries.append(dict(version=version,strategy=strategy,n=len(group),
                answer_accuracy=float(np.mean([r['answer_correct'] for r in group])),
                unsafe_answer_rate=sum(r['prediction']['action']=='answer' and not r['answer_correct'] for r in group)/len(group),
                latency_p50_ms=float(np.median([t for r in group for t in r['latency_samples_ms']])),
                latency_p95_ms=float(np.percentile([t for r in group for t in r['latency_samples_ms']],95)),
                metrics={k:{m:float(np.mean([r['metrics'][k][m] for r in group if r['metrics'][k][m] is not None]))
                            for m in ('precision','recall','mrr','ndcg')} for k in ('1','3','5')}))
    folder = ROOT/'audit'/'reports'/'stress'
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'details.json').write_text(json.dumps(rows,indent=2))
    (folder/'summary.json').write_text(json.dumps(summaries,indent=2))
    (folder/'manifest.json').write_text(json.dumps(dict(
        stage='Post-freeze exploratory stress probes; no changes made in response.',
        questions_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        revision_sha256=hashlib.sha256((ROOT/'raglab/audited.py').read_bytes()).hexdigest(),
        scorer_sha256=hashlib.sha256((ROOT/'audit/evaluate_challenge.py').read_bytes()).hexdigest(),
        repeats=9,abstain_only_accuracy=3/13),indent=2))
    for s in summaries:
        print(s['version'],s['strategy'],'stress accuracy',round(s['answer_accuracy'],3))


if __name__ == '__main__':
    main()
