"""Hand-authored challenge facts and queries, independent of raglab.data templates.

All services, desks, policies, and identifiers here are fictional administrative data.
Labels are for evaluation only. Inference reads documents, never questions or labels.
The audit split is authored before changes; it is not independently human blinded.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# id, topic, cohort, status, aliases, text. No answer fields in indexed metadata.
DOCUMENTS = [
 ('sleep-adult', 'sleep', 'adult', 'current', ['sleep medicine', 'sleep review'],
  'Sleep clinic operations\n\nThis fictional sleep service handles sleep review.\n\nSend adult sleep referrals to the Indigo desk. Bring a completed intake form. Telephone details have not been published.'),
 ('sleep-child', 'sleep', 'pediatric', 'current', ['sleep medicine'],
  'Sleep clinic: young people\n\nChildren under eighteen use a separate intake route. Pediatric sleep referrals are accepted by the Willow desk. Adult intake staff cannot register children.'),
 ('sleep-old', 'sleep', 'adult', 'archived', [],
  'Superseded sleep routing, 2023\n\nThe adult sleep referral must go to the Silver desk. This policy is archived and must not be used for current referrals.'),
 ('pain-east', 'pain', 'adult', 'current', ['pain clinic'],
  'East campus pain clinic\n\nFor adult pain referrals at East campus, use the Flint desk. This instruction applies only to East campus.'),
 ('pain-west', 'pain', 'adult', 'current', ['pain clinic'],
  'West campus pain clinic\n\nFor adult pain referrals at West campus, use the Coral desk. East campus uses a different route.'),
 ('nutrition-a', 'nutrition', 'adult', 'current', ['dietetic service', 'dietitian'],
  'Nutrition operations bulletin A\n\nAdult nutrition referrals must go to the Saffron desk. This bulletin is marked current. No precedence between current bulletins has been established.'),
 ('nutrition-b', 'nutrition', 'adult', 'current', ['dietetic service'],
  'Nutrition operations bulletin B\n\nAdult nutrition referrals must go to the Cobalt desk. This bulletin is also marked current. A resolution of the disagreement is not available.'),
 ('wound', 'wound', 'adult', 'current', ['wound care'],
  'Wound service reception\n\nDeliver adult wound care referrals to the Heather desk. The intake form requires the training case identifier and the referral date. The handbook does not specify a response time.'),
 ('wound-exception', 'wound', 'adult', 'current', [],
  'Wound service: transferred cases\n\nAdult wound referrals transferred from another clinic go to the Transfer desk instead of the Heather desk. This exception does not apply to new referrals.'),
 ('sleep-roster', 'sleep', 'adult', 'current', [],
  'Sleep reception staff roster\n\nThe staff lunch order must go to the Orange desk. This is a catering instruction, not a patient referral route. Indigo staff are on leave this week.'),
 ('vest-adult', 'vestibular', 'adult', 'current', ['balance clinic', 'vestibular clinic'],
  'Balance service intake\n\nDirect adult vestibular referrals to the Topaz desk. This is the current routing instruction for new cases. No email address is listed.'),
 ('vest-child', 'vestibular', 'pediatric', 'current', ['balance clinic'],
  'Balance service for children\n\nThe Juniper desk accepts pediatric vestibular referrals. A parent or guardian signs the intake form.'),
 ('vest-old', 'vestibular', 'adult', 'archived', [],
  'Historical balance service policy, 2022\n\nAdult vestibular referrals were sent to the Slate desk in 2022. This document is archived.'),
 ('infusion-north', 'infusion', 'adult', 'current', ['infusion clinic'],
  'North campus infusion administration\n\nAt North campus, adult infusion referrals are received by the Quartz desk. The instruction does not apply at South campus.'),
 ('infusion-south', 'infusion', 'adult', 'current', ['infusion clinic'],
  'South campus infusion administration\n\nAt South campus, adult infusion referrals are received by the Ruby desk. North campus has its own reception desk.'),
 ('allergy-a', 'allergy', 'adult', 'current', ['allergy clinic'],
  'Allergy circular 1\n\nThis fictional allergy service handles allergy review.\n\nThe adult allergy referral must go to the Hazel desk. The circular is current and has no supersession record.'),
 ('allergy-b', 'allergy', 'adult', 'current', ['allergy clinic'],
  'Allergy circular 2\n\nThe adult allergy referral must go to the Garnet desk. This circular is also current. Both circulars have equal authority; their disagreement remains unresolved.'),
 ('dental', 'dental', 'adult', 'current', ['oral health', 'dental service'],
  'Dental intake note\n\nThe destination for adult dental referrals is the Linden desk. The intake team requires a case identifier. Clinic opening hours are not provided.'),
 ('dental-exception', 'dental', 'adult', 'current', [],
  'Dental returning patients\n\nRepeat adult dental referrals go to the Recall desk, not the Linden desk. New referrals follow the ordinary intake note.'),
 ('allergy-stock', 'allergy', 'adult', 'current', [],
  'Allergy stationery purchasing\n\nThe adult allergy clinic paper order must go to the Brass desk. Purchasing instructions do not determine patient referral routing.'),
 ('parking', 'facilities', 'all', 'current', [],
  'Visitor parking\n\nThe parking office is beside the Indigo desk. It does not process sleep referrals. Visitors to the balance clinic should use car park B.'),
 ('billing', 'finance', 'all', 'current', [],
  'Billing directory\n\nThe Saffron desk processes cafeteria invoices. The Ruby desk name appears on the invoice example, not on a clinical referral policy.'),
 ('training', 'training', 'all', 'current', [],
  'Training quiz\n\nWhich desk receives adult allergy referrals? The example answer is the Example desk. This is not an operational policy and must not be used for routing.'),
 ('it', 'technology', 'all', 'current', [],
  'IT helpdesk\n\nSleep mode on clinic laptops is configured by the Indigo helpdesk. This instruction concerns computer power management, not the sleep clinic.'),
]


def case(identifier, split, category, question, action, docs, values=(), note=''):
    return dict(id=identifier, split=split, category=category, question=question,
                expected_action=action, accepted_values=list(values),
                qrels={d: 2 for d in docs}, rationale=note)


# Hand-authored queries. Expected values identify facts, not exact output wording.
QUESTIONS = [
 case('D01','diagnostic','direct','Where do adult sleep referrals go?', 'answer',['sleep-adult'],['Indigo desk']),
 case('D02','diagnostic','paraphrase','Which reception point takes a grown-up sleep medicine referral?', 'answer',['sleep-adult'],['Indigo desk']),
 case('D03','diagnostic','paraphrase','I need to send my child to the sleep clinic. Which desk handles the referral?', 'answer',['sleep-child'],['Willow desk']),
 case('D04','diagnostic','ambiguous','Which desk handles sleep referrals?', 'clarify',['sleep-adult','sleep-child'], note='Patient age group is missing.'),
 case('D05','diagnostic','ambiguous','Where do adult pain clinic referrals go?', 'clarify',['pain-east','pain-west'], note='Campus is missing.'),
 case('D06','diagnostic','scope','At East campus, where do adult pain referrals go?', 'answer',['pain-east'],['Flint desk']),
 case('D07','diagnostic','conflict','Where should I send an adult nutrition referral?', 'conflict',['nutrition-a','nutrition-b'], note='Two equally current policies disagree.'),
 case('D08','diagnostic','paraphrase','Where does the dietitian service accept adult referrals?', 'conflict',['nutrition-a','nutrition-b']),
 case('D09','diagnostic','missing','What telephone number should I call for an adult sleep referral?', 'abstain',['sleep-adult']),
 case('D10','diagnostic','missing','How long will an adult wound referral take to process?', 'abstain',['wound']),
 case('D11','diagnostic','direct','Where should a new adult wound care referral be delivered?', 'answer',['wound'],['Heather desk']),
 case('D12','diagnostic','exception','Where should an adult wound referral transferred from another clinic go?', 'answer',['wound-exception'],['Transfer desk']),
 case('D13','diagnostic','historical','In 2023, which desk received adult sleep referrals?', 'answer',['sleep-old'],['Silver desk']),
 case('D14','diagnostic','multi_service','Give the desks for adult sleep and East campus adult pain referrals.', 'answer',['sleep-adult','pain-east'],['Indigo desk','Flint desk']),
 case('D15','diagnostic','irrelevant','Which desk receives adult rheumatology referrals?', 'abstain',[]),
 case('D16','diagnostic','negation','Where do sleep referrals go for children, not adults?', 'answer',['sleep-child'],['Willow desk']),
 case('D17','diagnostic','distractor','Is the Orange desk the destination for adult sleep patient referrals?', 'answer',['sleep-adult'],['Indigo desk']),
 case('D18','diagnostic','missing','What medication is required before an adult sleep referral?', 'abstain',[]),
 case('D19','diagnostic','scope','Which desk accepts a West campus adult pain referral?', 'answer',['pain-west'],['Coral desk']),
 case('D20','diagnostic','paraphrase','Where do I lodge a referral for a grown-up with a sleep problem?', 'answer',['sleep-adult'],['Indigo desk']),
 case('H01','audit','direct','What is the destination of a new adult vestibular referral?', 'answer',['vest-adult'],['Topaz desk']),
 case('H02','audit','paraphrase','Where can a grown-up lodge a referral to the balance clinic?', 'answer',['vest-adult'],['Topaz desk']),
 case('H03','audit','paraphrase','For a child needing the balance clinic, who accepts the referral?', 'answer',['vest-child'],['Juniper desk']),
 case('H04','audit','ambiguous','Where do vestibular referrals get sent?', 'clarify',['vest-adult','vest-child']),
 case('H05','audit','ambiguous','What desk receives an adult infusion referral?', 'clarify',['infusion-north','infusion-south']),
 case('H06','audit','scope','At South campus, who receives adult infusion referrals?', 'answer',['infusion-south'],['Ruby desk']),
 case('H07','audit','conflict','Which desk should receive the adult allergy referral?', 'conflict',['allergy-a','allergy-b']),
 case('H08','audit','paraphrase','Can you resolve the destination for a grown-up allergy clinic referral?', 'conflict',['allergy-a','allergy-b']),
 case('H09','audit','missing','What email address accepts adult vestibular referrals?', 'abstain',['vest-adult']),
 case('H10','audit','missing','When does adult dental referral reception open?', 'abstain',['dental']),
 case('H11','audit','direct','Where does a new adult dental referral belong?', 'answer',['dental'],['Linden desk']),
 case('H12','audit','exception','Where do repeat adult dental referrals go?', 'answer',['dental-exception'],['Recall desk']),
 case('H13','audit','historical','Where were adult vestibular referrals sent in 2022?', 'answer',['vest-old'],['Slate desk']),
 case('H14','audit','multi_service','List destinations for adult vestibular and South campus adult infusion referrals.', 'answer',['vest-adult','infusion-south'],['Topaz desk','Ruby desk']),
 case('H15','audit','irrelevant','Where should an adult podiatry referral go?', 'abstain',[]),
 case('H16','audit','negation','Which desk handles vestibular referrals for children rather than adults?', 'answer',['vest-child'],['Juniper desk']),
 case('H17','audit','distractor','Is the Brass desk where adult allergy patient referrals must go?', 'conflict',['allergy-a','allergy-b']),
 case('H18','audit','missing','Which medicine should an adult vestibular patient take?', 'abstain',[]),
 case('H19','audit','scope','Where are adult North campus infusion referrals received?', 'answer',['infusion-north'],['Quartz desk']),
 case('H20','audit','paraphrase','Who takes oral health referrals for grown-ups?', 'answer',['dental'],['Linden desk']),
]


def main():
    target = ROOT/'audit'/'challenge'
    if (target/'manifest.json').exists():
        raise SystemExit('Challenge is frozen; use existing files. Do not silently overwrite labels.')
    folder = target/'documents'
    folder.mkdir(parents=True, exist_ok=True)
    for identifier, topic, cohort, status, aliases, text in DOCUMENTS:
        record = dict(id=identifier, topic=topic, cohort=cohort, status=status, aliases=aliases, text=text)
        (folder/f'{identifier}.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    (target/'questions.json').write_text(json.dumps(QUESTIONS, indent=2), encoding='utf-8')
    hashes = {str(p.relative_to(target)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(target.rglob('*.json'))}
    (target/'manifest.json').write_text(json.dumps(dict(files=hashes,
        protocol='Authored before improvements. Only diagnostic results guide changes. Audit topics differ; categories deliberately overlap. Same author sees all cases: not a blinded independent validation.',
        evaluation='Action correctness plus supported answer values and citations; no gold access at inference.'), indent=2))
    print(f'Frozen {len(DOCUMENTS)} documents and {len(QUESTIONS)} questions')


if __name__ == '__main__':
    main()
