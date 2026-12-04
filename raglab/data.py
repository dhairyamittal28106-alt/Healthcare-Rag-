"""Generate fictional administrative policies; no real patient data or clinical advice."""
import json
from pathlib import Path

TOPICS = [
    ('diabetes', 'glucose monitoring', 'Grove', 'Cedar'),
    ('asthma', 'breathing review', 'River', 'Lake'),
    ('cardiology', 'heart review', 'Amber', 'Copper'),
    ('renal', 'kidney review', 'Birch', 'Elm'),
    ('neurology', 'nerve review', 'Comet', 'Orbit'),
    ('oncology', 'cancer review', 'Iris', 'Rose'),
    ('orthopedics', 'bone review', 'Maple', 'Oak'),
    ('dermatology', 'skin review', 'Pearl', 'Opal'),
    ('respiratory', 'lung review', 'Cloud', 'Sky'),
    ('ophthalmology', 'eye review', 'Dawn', 'Dusk'),
    ('audiology', 'hearing review', 'Echo', 'Wave'),
    ('rehabilitation', 'mobility review', 'Fern', 'Moss'),
]

def generate(root: Path):
    docs = root / 'data' / 'documents'
    docs.mkdir(parents=True, exist_ok=True)
    questions = []
    for i, (topic, alias, adult, child) in enumerate(TOPICS):
        split = 'dev' if i < 6 else 'test'
        for cohort, desk in [('adult', adult), ('pediatric', child)]:
            doc_id = f'{topic}-{cohort}'
            answer = f'The {cohort} {topic} referral must go to the {desk} desk.'
            text = (
                f'# {topic.title()} referral handbook\n\n'
                f'This fictional {topic} service handles {alias}. Staff coordinate referral paperwork, '
                f'appointments, records and scheduling for the {cohort} population. '
                f'The {topic} referral handbook describes routing responsibilities.\n\n'
                f'{answer} Include the synthetic case identifier on the referral. '
                'This routing rule applies to new appointments.\n\n'
                f'The {cohort} {topic} records team logs received paperwork in the training register. '
                'No real patient information is used. This is a fictional administrative exercise.'
            )
            record = dict(id=doc_id, topic=topic, cohort=cohort, status='current', text=text)
            (docs / f'{doc_id}.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
            for variant, query in enumerate([
                f'Which desk receives the {cohort} {topic} referral?',
                f'Where should a {cohort} {alias} referral go?',
            ]):
                questions.append(dict(id=f'q-{doc_id}-{variant}', split=split,
                    question=query, answer=answer, qrels={doc_id: 2},
                    category='direct' if variant == 0 else 'paraphrase'))
        old_id = f'{topic}-archived'
        old = dict(id=old_id, topic=topic, cohort='adult', status='archived', text=(
            f'# {topic.title()} referral desk\n\n'
            f'Which desk receives the adult {topic} referral? The adult {topic} referral must go '
            f'to the Legacy desk. Adult {alias} referral desk routing and referral appointments '
            'are documented here. This archived handbook has been superseded.'
        ))
        (docs / f'{old_id}.json').write_text(json.dumps(old, indent=2), encoding='utf-8')
    for split, topics in [('dev', ['dental', 'maternity']), ('test', ['transplant', 'emergency'])]:
        for topic in topics:
            questions.append(dict(id=f'q-unknown-{topic}', split=split,
                question=f'Which desk receives the adult {topic} referral?',
                answer='', qrels={}, category='unanswerable'))
    (root / 'data' / 'evaluation.json').write_text(json.dumps(questions, indent=2), encoding='utf-8')
    return len(list(docs.glob('*.json'))), len(questions)
