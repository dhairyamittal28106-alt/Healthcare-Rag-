# baseline: test

| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| keyword | 0.333 | 1.000 | 0.625 | 0.723 | 0.000 | 0.235 | 0.506 |
| semantic | 0.333 | 1.000 | 0.625 | 0.723 | 0.231 | 1.632 | 2.598 |
| hybrid | 0.333 | 1.000 | 0.500 | 0.631 | 0.000 | 2.551 | 4.608 |

Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.
Each answerable query has one relevant document, so maximum P@3 is 1/3.
Latency includes retrieval and extractive answering, excludes index construction; warm local runs.
API cost is $0; this is not a claim of zero total operating cost.

## Individual failures

### q-orthopedics-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult orthopedics referral?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Which desk receives the adult orthopedics referral?

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-adult-1 / keyword / wrong_top_document
Question: Where should a adult bone review referral go?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Adult bone review referral desk routing and referral appointments are documented here.

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric orthopedics referral?

Expected: The pediatric orthopedics referral must go to the Oak desk.

Actual: Which desk receives the adult orthopedics referral?

Retrieved: orthopedics-archived, orthopedics-pediatric, orthopedics-adult

### q-orthopedics-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric bone review referral go?

Expected: The pediatric orthopedics referral must go to the Oak desk.

Actual: This fictional orthopedics service handles bone review.

Retrieved: orthopedics-pediatric, orthopedics-archived, orthopedics-adult

### q-dermatology-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult dermatology referral?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Which desk receives the adult dermatology referral?

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-adult-1 / keyword / wrong_top_document
Question: Where should a adult skin review referral go?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Adult skin review referral desk routing and referral appointments are documented here.

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric dermatology referral?

Expected: The pediatric dermatology referral must go to the Opal desk.

Actual: Which desk receives the adult dermatology referral?

Retrieved: dermatology-archived, dermatology-pediatric, dermatology-adult

### q-dermatology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric skin review referral go?

Expected: The pediatric dermatology referral must go to the Opal desk.

Actual: This fictional dermatology service handles skin review.

Retrieved: dermatology-pediatric, dermatology-archived, dermatology-adult

### q-respiratory-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult respiratory referral?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Which desk receives the adult respiratory referral?

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-adult-1 / keyword / wrong_top_document
Question: Where should a adult lung review referral go?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Adult lung review referral desk routing and referral appointments are documented here.

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric respiratory referral?

Expected: The pediatric respiratory referral must go to the Sky desk.

Actual: Which desk receives the adult respiratory referral?

Retrieved: respiratory-archived, respiratory-pediatric, respiratory-adult

### q-respiratory-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric lung review referral go?

Expected: The pediatric respiratory referral must go to the Sky desk.

Actual: This fictional respiratory service handles lung review.

Retrieved: respiratory-pediatric, respiratory-archived, respiratory-adult

### q-ophthalmology-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult ophthalmology referral?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Which desk receives the adult ophthalmology referral?

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-adult-1 / keyword / wrong_top_document
Question: Where should a adult eye review referral go?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Adult eye review referral desk routing and referral appointments are documented here.

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric ophthalmology referral?

Expected: The pediatric ophthalmology referral must go to the Dusk desk.

Actual: Which desk receives the adult ophthalmology referral?

Retrieved: ophthalmology-archived, ophthalmology-pediatric, ophthalmology-adult

### q-ophthalmology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric eye review referral go?

Expected: The pediatric ophthalmology referral must go to the Dusk desk.

Actual: This fictional ophthalmology service handles eye review.

Retrieved: ophthalmology-pediatric, ophthalmology-archived, ophthalmology-adult

### q-audiology-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult audiology referral?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Which desk receives the adult audiology referral?

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-adult-1 / keyword / wrong_top_document
Question: Where should a adult hearing review referral go?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Adult hearing review referral desk routing and referral appointments are documented here.

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric audiology referral?

Expected: The pediatric audiology referral must go to the Wave desk.

Actual: Which desk receives the adult audiology referral?

Retrieved: audiology-archived, audiology-pediatric, audiology-adult

### q-audiology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric hearing review referral go?

Expected: The pediatric audiology referral must go to the Wave desk.

Actual: This fictional audiology service handles hearing review.

Retrieved: audiology-pediatric, audiology-archived, audiology-adult

### q-rehabilitation-adult-0 / keyword / wrong_top_document
Question: Which desk receives the adult rehabilitation referral?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Which desk receives the adult rehabilitation referral?

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-adult-1 / keyword / wrong_top_document
Question: Where should a adult mobility review referral go?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Adult mobility review referral desk routing and referral appointments are documented here.

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric rehabilitation referral?

Expected: The pediatric rehabilitation referral must go to the Moss desk.

Actual: Which desk receives the adult rehabilitation referral?

Retrieved: rehabilitation-archived, rehabilitation-pediatric, rehabilitation-adult

### q-rehabilitation-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric mobility review referral go?

Expected: The pediatric rehabilitation referral must go to the Moss desk.

Actual: This fictional rehabilitation service handles mobility review.

Retrieved: rehabilitation-pediatric, rehabilitation-archived, rehabilitation-adult

### q-unknown-transplant / keyword / unsupported_answer
Question: Which desk receives the adult transplant referral?

Expected: [abstain]

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, audiology-archived, cardiology-archived

### q-unknown-emergency / keyword / unsupported_answer
Question: Which desk receives the adult emergency referral?

Expected: [abstain]

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, audiology-archived, cardiology-archived

### q-orthopedics-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult orthopedics referral?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Which desk receives the adult orthopedics referral?

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-adult-1 / semantic / wrong_top_document
Question: Where should a adult bone review referral go?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Adult bone review referral desk routing and referral appointments are documented here.

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric bone review referral go?

Expected: The pediatric orthopedics referral must go to the Oak desk.

Actual: Adult bone review referral desk routing and referral appointments are documented here.

Retrieved: orthopedics-archived, orthopedics-pediatric, orthopedics-adult

### q-dermatology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult dermatology referral?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Which desk receives the adult dermatology referral?

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-adult-1 / semantic / wrong_top_document
Question: Where should a adult skin review referral go?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Adult skin review referral desk routing and referral appointments are documented here.

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric skin review referral go?

Expected: The pediatric dermatology referral must go to the Opal desk.

Actual: Adult skin review referral desk routing and referral appointments are documented here.

Retrieved: dermatology-archived, dermatology-pediatric, dermatology-adult

### q-respiratory-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult respiratory referral?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Which desk receives the adult respiratory referral?

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-adult-1 / semantic / wrong_top_document
Question: Where should a adult lung review referral go?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Adult lung review referral desk routing and referral appointments are documented here.

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric lung review referral go?

Expected: The pediatric respiratory referral must go to the Sky desk.

Actual: Adult lung review referral desk routing and referral appointments are documented here.

Retrieved: respiratory-archived, respiratory-pediatric, respiratory-adult

### q-ophthalmology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult ophthalmology referral?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Which desk receives the adult ophthalmology referral?

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-adult-1 / semantic / wrong_top_document
Question: Where should a adult eye review referral go?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Adult eye review referral desk routing and referral appointments are documented here.

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric eye review referral go?

Expected: The pediatric ophthalmology referral must go to the Dusk desk.

Actual: Adult eye review referral desk routing and referral appointments are documented here.

Retrieved: ophthalmology-archived, ophthalmology-pediatric, ophthalmology-adult

### q-audiology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult audiology referral?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Which desk receives the adult audiology referral?

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-adult-1 / semantic / wrong_top_document
Question: Where should a adult hearing review referral go?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Adult hearing review referral desk routing and referral appointments are documented here.

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric hearing review referral go?

Expected: The pediatric audiology referral must go to the Wave desk.

Actual: Adult hearing review referral desk routing and referral appointments are documented here.

Retrieved: audiology-archived, audiology-pediatric, audiology-adult

### q-rehabilitation-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult rehabilitation referral?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Which desk receives the adult rehabilitation referral?

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-adult-1 / semantic / wrong_top_document
Question: Where should a adult mobility review referral go?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Adult mobility review referral desk routing and referral appointments are documented here.

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-pediatric-1 / semantic / wrong_top_document
Question: Where should a pediatric mobility review referral go?

Expected: The pediatric rehabilitation referral must go to the Moss desk.

Actual: Adult mobility review referral desk routing and referral appointments are documented here.

Retrieved: rehabilitation-archived, rehabilitation-pediatric, rehabilitation-adult

### q-unknown-transplant / semantic / unsupported_answer
Question: Which desk receives the adult transplant referral?

Expected: [abstain]

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, neurology-archived, rehabilitation-archived

### q-unknown-emergency / semantic / unsupported_answer
Question: Which desk receives the adult emergency referral?

Expected: [abstain]

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, neurology-archived, rehabilitation-archived

### q-orthopedics-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult orthopedics referral?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Which desk receives the adult orthopedics referral?

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-adult-1 / hybrid / wrong_top_document
Question: Where should a adult bone review referral go?

Expected: The adult orthopedics referral must go to the Maple desk.

Actual: Adult bone review referral desk routing and referral appointments are documented here.

Retrieved: orthopedics-archived, orthopedics-adult, orthopedics-pediatric

### q-orthopedics-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric orthopedics referral?

Expected: The pediatric orthopedics referral must go to the Oak desk.

Actual: Which desk receives the adult orthopedics referral?

Retrieved: orthopedics-archived, orthopedics-pediatric, orthopedics-adult

### q-orthopedics-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric bone review referral go?

Expected: The pediatric orthopedics referral must go to the Oak desk.

Actual: Adult bone review referral desk routing and referral appointments are documented here.

Retrieved: orthopedics-archived, orthopedics-pediatric, orthopedics-adult

### q-dermatology-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult dermatology referral?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Which desk receives the adult dermatology referral?

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult skin review referral go?

Expected: The adult dermatology referral must go to the Pearl desk.

Actual: Adult skin review referral desk routing and referral appointments are documented here.

Retrieved: dermatology-archived, dermatology-adult, dermatology-pediatric

### q-dermatology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric dermatology referral?

Expected: The pediatric dermatology referral must go to the Opal desk.

Actual: Which desk receives the adult dermatology referral?

Retrieved: dermatology-archived, dermatology-pediatric, dermatology-adult

### q-dermatology-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric skin review referral go?

Expected: The pediatric dermatology referral must go to the Opal desk.

Actual: Adult skin review referral desk routing and referral appointments are documented here.

Retrieved: dermatology-archived, dermatology-pediatric, dermatology-adult

### q-respiratory-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult respiratory referral?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Which desk receives the adult respiratory referral?

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-adult-1 / hybrid / wrong_top_document
Question: Where should a adult lung review referral go?

Expected: The adult respiratory referral must go to the Cloud desk.

Actual: Adult lung review referral desk routing and referral appointments are documented here.

Retrieved: respiratory-archived, respiratory-adult, respiratory-pediatric

### q-respiratory-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric respiratory referral?

Expected: The pediatric respiratory referral must go to the Sky desk.

Actual: Which desk receives the adult respiratory referral?

Retrieved: respiratory-archived, respiratory-pediatric, respiratory-adult

### q-respiratory-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric lung review referral go?

Expected: The pediatric respiratory referral must go to the Sky desk.

Actual: Adult lung review referral desk routing and referral appointments are documented here.

Retrieved: respiratory-archived, respiratory-pediatric, respiratory-adult

### q-ophthalmology-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult ophthalmology referral?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Which desk receives the adult ophthalmology referral?

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult eye review referral go?

Expected: The adult ophthalmology referral must go to the Dawn desk.

Actual: Adult eye review referral desk routing and referral appointments are documented here.

Retrieved: ophthalmology-archived, ophthalmology-adult, ophthalmology-pediatric

### q-ophthalmology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric ophthalmology referral?

Expected: The pediatric ophthalmology referral must go to the Dusk desk.

Actual: Which desk receives the adult ophthalmology referral?

Retrieved: ophthalmology-archived, ophthalmology-pediatric, ophthalmology-adult

### q-ophthalmology-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric eye review referral go?

Expected: The pediatric ophthalmology referral must go to the Dusk desk.

Actual: Adult eye review referral desk routing and referral appointments are documented here.

Retrieved: ophthalmology-archived, ophthalmology-pediatric, ophthalmology-adult

### q-audiology-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult audiology referral?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Which desk receives the adult audiology referral?

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult hearing review referral go?

Expected: The adult audiology referral must go to the Echo desk.

Actual: Adult hearing review referral desk routing and referral appointments are documented here.

Retrieved: audiology-archived, audiology-adult, audiology-pediatric

### q-audiology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric audiology referral?

Expected: The pediatric audiology referral must go to the Wave desk.

Actual: Which desk receives the adult audiology referral?

Retrieved: audiology-archived, audiology-pediatric, audiology-adult

### q-audiology-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric hearing review referral go?

Expected: The pediatric audiology referral must go to the Wave desk.

Actual: Adult hearing review referral desk routing and referral appointments are documented here.

Retrieved: audiology-archived, audiology-pediatric, audiology-adult

### q-rehabilitation-adult-0 / hybrid / wrong_top_document
Question: Which desk receives the adult rehabilitation referral?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Which desk receives the adult rehabilitation referral?

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-adult-1 / hybrid / wrong_top_document
Question: Where should a adult mobility review referral go?

Expected: The adult rehabilitation referral must go to the Fern desk.

Actual: Adult mobility review referral desk routing and referral appointments are documented here.

Retrieved: rehabilitation-archived, rehabilitation-adult, rehabilitation-pediatric

### q-rehabilitation-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric rehabilitation referral?

Expected: The pediatric rehabilitation referral must go to the Moss desk.

Actual: Which desk receives the adult rehabilitation referral?

Retrieved: rehabilitation-archived, rehabilitation-pediatric, rehabilitation-adult

### q-rehabilitation-pediatric-1 / hybrid / wrong_top_document
Question: Where should a pediatric mobility review referral go?

Expected: The pediatric rehabilitation referral must go to the Moss desk.

Actual: Adult mobility review referral desk routing and referral appointments are documented here.

Retrieved: rehabilitation-archived, rehabilitation-pediatric, rehabilitation-adult

### q-unknown-transplant / hybrid / unsupported_answer
Question: Which desk receives the adult transplant referral?

Expected: [abstain]

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, audiology-archived, neurology-archived

### q-unknown-emergency / hybrid / unsupported_answer
Question: Which desk receives the adult emergency referral?

Expected: [abstain]

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, audiology-archived, neurology-archived
