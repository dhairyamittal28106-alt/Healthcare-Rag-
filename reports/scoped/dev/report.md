# scoped: dev

| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| keyword | 0.333 | 1.000 | 1.000 | 1.000 | 0.462 | 0.861 | 1.509 |
| semantic | 0.333 | 1.000 | 1.000 | 1.000 | 0.000 | 3.705 | 5.668 |
| hybrid | 0.333 | 1.000 | 1.000 | 1.000 | 0.231 | 3.841 | 4.984 |

Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.
Each answerable query has one relevant document, so maximum P@3 is 1/3.
Latency includes retrieval and extractive answering, excludes index construction; warm local runs.
API cost is $0; this is not a claim of zero total operating cost.

## Individual failures

### q-diabetes-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-adult, asthma-adult, audiology-adult

### q-diabetes-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, asthma-pediatric, audiology-pediatric

### q-asthma-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-adult, audiology-adult, cardiology-adult

### q-asthma-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, audiology-pediatric, cardiology-pediatric

### q-cardiology-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-adult, asthma-adult, audiology-adult

### q-cardiology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, asthma-pediatric, audiology-pediatric

### q-renal-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-adult, asthma-adult, audiology-adult

### q-renal-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, asthma-pediatric, audiology-pediatric

### q-neurology-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-adult, asthma-adult, audiology-adult

### q-neurology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, asthma-pediatric, audiology-pediatric

### q-oncology-adult-1 / keyword / evidence_or_sentence_selection
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-adult, asthma-adult, audiology-adult

### q-oncology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, asthma-pediatric, audiology-pediatric

### q-unknown-dental / keyword / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: The adult asthma referral must go to the River desk.

Retrieved: asthma-adult, audiology-adult, cardiology-adult

### q-unknown-maternity / keyword / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: The adult asthma referral must go to the River desk.

Retrieved: asthma-adult, audiology-adult, cardiology-adult

### q-diabetes-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: # Diabetes referral handbook

Retrieved: diabetes-adult, orthopedics-adult, asthma-adult

### q-diabetes-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-adult, cardiology-adult, asthma-adult

### q-diabetes-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric diabetes referral?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: # Diabetes referral handbook

Retrieved: diabetes-pediatric, oncology-pediatric, cardiology-pediatric

### q-diabetes-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, orthopedics-pediatric, ophthalmology-pediatric

### q-asthma-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult asthma referral?

Expected: The adult asthma referral must go to the River desk.

Actual: # Asthma referral handbook

Retrieved: asthma-adult, renal-adult, neurology-adult

### q-asthma-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-adult, renal-adult, respiratory-adult

### q-asthma-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric asthma referral?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: # Asthma referral handbook

Retrieved: asthma-pediatric, renal-pediatric, respiratory-pediatric

### q-asthma-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, renal-pediatric, respiratory-pediatric

### q-cardiology-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult cardiology referral?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: # Cardiology referral handbook

Retrieved: cardiology-adult, ophthalmology-adult, neurology-adult

### q-cardiology-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-adult, neurology-adult, ophthalmology-adult

### q-cardiology-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric cardiology referral?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: # Cardiology referral handbook

Retrieved: cardiology-pediatric, neurology-pediatric, ophthalmology-pediatric

### q-cardiology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, neurology-pediatric, ophthalmology-pediatric

### q-renal-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult renal referral?

Expected: The adult renal referral must go to the Birch desk.

Actual: # Renal referral handbook

Retrieved: renal-adult, dermatology-adult, asthma-adult

### q-renal-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-adult, asthma-adult, dermatology-adult

### q-renal-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric renal referral?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: # Renal referral handbook

Retrieved: renal-pediatric, asthma-pediatric, dermatology-pediatric

### q-renal-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, asthma-pediatric, dermatology-pediatric

### q-neurology-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult neurology referral?

Expected: The adult neurology referral must go to the Comet desk.

Actual: # Neurology referral handbook

Retrieved: neurology-adult, cardiology-adult, audiology-adult

### q-neurology-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-adult, audiology-adult, cardiology-adult

### q-neurology-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric neurology referral?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: # Neurology referral handbook

Retrieved: neurology-pediatric, cardiology-pediatric, audiology-pediatric

### q-neurology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, audiology-pediatric, cardiology-pediatric

### q-oncology-adult-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the adult oncology referral?

Expected: The adult oncology referral must go to the Iris desk.

Actual: # Oncology referral handbook

Retrieved: oncology-adult, rehabilitation-adult, orthopedics-adult

### q-oncology-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-adult, orthopedics-adult, dermatology-adult

### q-oncology-pediatric-0 / semantic / evidence_or_sentence_selection
Question: Which desk receives the pediatric oncology referral?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: # Oncology referral handbook

Retrieved: oncology-pediatric, orthopedics-pediatric, respiratory-pediatric

### q-oncology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, orthopedics-pediatric, dermatology-pediatric

### q-unknown-dental / semantic / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: The adult ophthalmology referral must go to the Dawn desk.

Retrieved: ophthalmology-adult, dermatology-adult, orthopedics-adult

### q-unknown-maternity / semantic / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: The adult ophthalmology referral must go to the Dawn desk.

Retrieved: ophthalmology-adult, dermatology-adult, orthopedics-adult

### q-diabetes-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: # Diabetes referral handbook

Retrieved: diabetes-adult

### q-diabetes-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-adult, asthma-adult, cardiology-adult

### q-diabetes-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, asthma-pediatric, dermatology-pediatric

### q-asthma-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult asthma referral?

Expected: The adult asthma referral must go to the River desk.

Actual: # Asthma referral handbook

Retrieved: asthma-adult

### q-asthma-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-adult, neurology-adult, audiology-adult

### q-asthma-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, renal-pediatric, respiratory-pediatric

### q-cardiology-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult cardiology referral?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: # Cardiology referral handbook

Retrieved: cardiology-adult

### q-cardiology-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-adult, neurology-adult, ophthalmology-adult

### q-cardiology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, neurology-pediatric, ophthalmology-pediatric

### q-renal-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult renal referral?

Expected: The adult renal referral must go to the Birch desk.

Actual: # Renal referral handbook

Retrieved: renal-adult

### q-renal-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-adult, asthma-adult, dermatology-adult

### q-renal-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, asthma-pediatric, dermatology-pediatric

### q-neurology-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult neurology referral?

Expected: The adult neurology referral must go to the Comet desk.

Actual: # Neurology referral handbook

Retrieved: neurology-adult

### q-neurology-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-adult, audiology-adult, cardiology-adult

### q-neurology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, audiology-pediatric, cardiology-pediatric

### q-oncology-adult-0 / hybrid / evidence_or_sentence_selection
Question: Which desk receives the adult oncology referral?

Expected: The adult oncology referral must go to the Iris desk.

Actual: # Oncology referral handbook

Retrieved: oncology-adult

### q-oncology-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-adult, dermatology-adult, orthopedics-adult

### q-oncology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, orthopedics-pediatric, dermatology-pediatric

### q-unknown-dental / hybrid / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: The adult asthma referral must go to the River desk.

Retrieved: asthma-adult, audiology-adult, cardiology-adult

### q-unknown-maternity / hybrid / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: The adult asthma referral must go to the River desk.

Retrieved: asthma-adult, audiology-adult, cardiology-adult
