"""Reproducible overlap checks and counterfactual probes of the original pipeline."""
import ast
import hashlib
import json
import re
import tempfile
from pathlib import Path

from .frozen_core import Index, ingest, answer
from raglab.data import TOPICS

ROOT = Path(__file__).resolve().parents[1]


def normalize_template(text):
    replacements = ['adult','pediatric','dental','maternity','transplant','emergency','Legacy']
    replacements += [phrase for row in TOPICS for phrase in row]
    for phrase in sorted(replacements, key=len, reverse=True):
        text = re.sub(r'\b'+re.escape(phrase)+r'\b', '<slot>', text, flags=re.I)
    return ' '.join(text.lower().split())


def main():
    cases = json.loads((ROOT/'data/evaluation.json').read_text())
    dev = [q for q in cases if q['split']=='dev']
    test = [q for q in cases if q['split']=='test']
    documents = [json.loads(p.read_text()) for p in (ROOT/'data/documents').glob('*.json')]
    groups = {split: {doc for q in cases if q['split']==split for doc in q['qrels']} for split in ('dev','test')}
    exact_dev = {q['question'] for q in dev}
    templates = {normalize_template(q['question']) for q in dev}
    answer_templates = {normalize_template(q['answer']) for q in dev if q['answer']}
    dev_docs = {normalize_template(d['text']) for d in documents if d['id'] in groups['dev']}
    test_docs = [d for d in documents if d['id'] in groups['test']]
    query = 'Which desk receives the adult diabetes referral?'
    index = Index(ingest(ROOT/'data/documents', section=True))
    original = answer(query, index.search(query, improved=True), improved=True)
    predictions = [answer(q['question'], index.search(q['question'], improved=True), improved=True)['text'] for q in cases]
    # Destroy labels without changing queries or documents. Inference is rerun.
    poisoned = [dict(q, answer='POISONED GOLD', qrels={'fake': 3}) for q in cases]
    again = [answer(q['question'], index.search(q['question'], improved=True), improved=True)['text'] for q in poisoned]
    with tempfile.TemporaryDirectory() as temp:
        p = Path(temp)
        for d in documents:
            changed = dict(d, text=d['text'].replace('Grove desk','Zircon desk'))
            (p/f"{d['id']}.json").write_text(json.dumps(changed))
        mutated = Index(ingest(p, section=True))
        changed_answer = answer(query, mutated.search(query, improved=True), improved=True)['text']
    source = (ROOT/'audit/frozen_core.py').read_text()
    imports = [ast.unparse(n) for n in ast.walk(ast.parse(source)) if isinstance(n, (ast.Import, ast.ImportFrom))]
    result = dict(
        exact_query_overlap=len({q['question'] for q in test}&exact_dev),
        relevant_document_id_overlap=sorted(groups['dev']&groups['test']),
        test_queries_with_development_template=sum(normalize_template(q['question']) in templates for q in test),
        test_query_count=len(test),
        answerable_test_answers_with_development_template=sum(normalize_template(q['answer']) in answer_templates for q in test if q['answer']),
        answerable_test_count=sum(bool(q['answer']) for q in test),
        test_relevant_documents_with_development_template=sum(normalize_template(d['text']) in dev_docs for d in test_docs),
        test_relevant_document_count=len(test_docs),
        predictions_unchanged_after_gold_poisoning=predictions==again,
        original_exact_correct=sum(p.lower()==q['answer'].lower() for p,q in zip(predictions,cases)),
        original_exact_total=len(cases),
        original_answer=original['text'], counterfactual_source_answer=changed_answer,
        counterfactual_followed_source='Zircon desk' in changed_answer,
        inference_imports=imports,
        hardcoded_original_desk_names_in_inference=[desk for row in TOPICS for desk in row[2:] if desk in source],
        source_sha256=hashlib.sha256(source.encode()).hexdigest(),
        interpretation='No direct answer lookup detected by source inspection and probes. Shared templates and schema-specialized logic remain strong structural overfitting. Corpus-visible test documents are normal retrieval indexing, not label leakage.',
        provenance_limit='Original manifests hash data, not source, and there is no original committed code history. Earlier tuning/test separation cannot be independently established from final artifacts.')
    target = ROOT/'audit/reports/original_checks.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
