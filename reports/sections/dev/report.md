# sections: dev

| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| keyword | 0.250 | 0.750 | 0.500 | 0.565 | 0.000 | 0.767 | 0.973 |
| semantic | 0.333 | 1.000 | 0.625 | 0.721 | 0.000 | 3.529 | 4.382 |
| hybrid | 0.250 | 0.750 | 0.500 | 0.563 | 0.000 | 3.599 | 4.332 |

Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.
Each answerable query has one relevant document, so maximum P@3 is 1/3.
Latency includes retrieval and extractive answering, excludes index construction; warm local runs.
API cost is $0; this is not a claim of zero total operating cost.

## Individual failures

### q-diabetes-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: Which desk receives the adult diabetes referral?

Retrieved: diabetes-archived, asthma-archived, audiology-archived

### q-diabetes-adult-1 / keyword / wrong_top_document
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: Adult glucose monitoring referral desk routing and referral appointments are documented here.

Retrieved: diabetes-archived, diabetes-adult, diabetes-pediatric

### q-diabetes-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric diabetes referral?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: Which desk receives the adult diabetes referral?

Retrieved: diabetes-archived, diabetes-pediatric, diabetes-adult

### q-diabetes-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, diabetes-adult, diabetes-archived

### q-asthma-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult asthma referral?

Expected: The adult asthma referral must go to the River desk.

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, audiology-archived, cardiology-archived

### q-asthma-adult-1 / keyword / wrong_top_document
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: Adult breathing review referral desk routing and referral appointments are documented here.

Retrieved: asthma-archived, asthma-adult, asthma-pediatric

### q-asthma-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric asthma referral?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, asthma-pediatric, asthma-adult

### q-asthma-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, asthma-adult, asthma-archived

### q-cardiology-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult cardiology referral?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, asthma-archived, audiology-archived

### q-cardiology-adult-1 / keyword / wrong_top_document
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Adult heart review referral desk routing and referral appointments are documented here.

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric cardiology referral?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, cardiology-pediatric, cardiology-adult

### q-cardiology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, cardiology-adult, cardiology-archived

### q-renal-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult renal referral?

Expected: The adult renal referral must go to the Birch desk.

Actual: Which desk receives the adult renal referral?

Retrieved: renal-archived, asthma-archived, audiology-archived

### q-renal-adult-1 / keyword / wrong_top_document
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: Adult kidney review referral desk routing and referral appointments are documented here.

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric renal referral?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: Which desk receives the adult renal referral?

Retrieved: renal-archived, renal-pediatric, renal-adult

### q-renal-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, renal-adult, renal-archived

### q-neurology-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult neurology referral?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Which desk receives the adult neurology referral?

Retrieved: neurology-archived, asthma-archived, audiology-archived

### q-neurology-adult-1 / keyword / wrong_top_document
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Adult nerve review referral desk routing and referral appointments are documented here.

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric neurology referral?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: Which desk receives the adult neurology referral?

Retrieved: neurology-archived, neurology-pediatric, neurology-adult

### q-neurology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, neurology-adult, neurology-archived

### q-oncology-adult-0 / keyword / retrieval_miss
Question: Which desk receives the adult oncology referral?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, asthma-archived, audiology-archived

### q-oncology-adult-1 / keyword / wrong_top_document
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Adult cancer review referral desk routing and referral appointments are documented here.

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-pediatric-0 / keyword / wrong_top_document
Question: Which desk receives the pediatric oncology referral?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, oncology-pediatric, oncology-adult

### q-oncology-pediatric-1 / keyword / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, oncology-adult, oncology-archived

### q-unknown-dental / keyword / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, audiology-archived, cardiology-archived

### q-unknown-maternity / keyword / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, audiology-archived, cardiology-archived

### q-diabetes-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: Which desk receives the adult diabetes referral?

Retrieved: diabetes-archived, diabetes-adult, diabetes-pediatric

### q-diabetes-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-adult, diabetes-pediatric, diabetes-archived

### q-diabetes-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric diabetes referral?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: # Diabetes referral desk

Retrieved: diabetes-archived, diabetes-adult, diabetes-pediatric

### q-diabetes-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, diabetes-adult, diabetes-archived

### q-asthma-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult asthma referral?

Expected: The adult asthma referral must go to the River desk.

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, asthma-adult, asthma-pediatric

### q-asthma-adult-1 / semantic / evidence_or_sentence_selection
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-adult, asthma-archived, asthma-pediatric

### q-asthma-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric asthma referral?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: # Asthma referral desk

Retrieved: asthma-archived, asthma-adult, asthma-pediatric

### q-asthma-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, asthma-adult, asthma-archived

### q-cardiology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult cardiology referral?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-adult-1 / semantic / wrong_top_document
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Adult heart review referral desk routing and referral appointments are documented here.

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric cardiology referral?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: # Cardiology referral desk

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, cardiology-adult, cardiology-archived

### q-renal-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult renal referral?

Expected: The adult renal referral must go to the Birch desk.

Actual: Which desk receives the adult renal referral?

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-adult-1 / semantic / wrong_top_document
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: Adult kidney review referral desk routing and referral appointments are documented here.

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric renal referral?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: # Renal referral desk

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, renal-adult, renal-archived

### q-neurology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult neurology referral?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Which desk receives the adult neurology referral?

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-adult-1 / semantic / wrong_top_document
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Adult nerve review referral desk routing and referral appointments are documented here.

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric neurology referral?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: # Neurology referral desk

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, neurology-adult, neurology-archived

### q-oncology-adult-0 / semantic / wrong_top_document
Question: Which desk receives the adult oncology referral?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-adult-1 / semantic / wrong_top_document
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Adult cancer review referral desk routing and referral appointments are documented here.

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-pediatric-0 / semantic / wrong_top_document
Question: Which desk receives the pediatric oncology referral?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: # Oncology referral desk

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-pediatric-1 / semantic / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, oncology-adult, oncology-archived

### q-unknown-dental / semantic / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, ophthalmology-archived, dermatology-archived

### q-unknown-maternity / semantic / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, ophthalmology-archived, dermatology-archived

### q-diabetes-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult diabetes referral?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: Which desk receives the adult diabetes referral?

Retrieved: diabetes-archived, audiology-archived, oncology-archived

### q-diabetes-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult glucose monitoring referral go?

Expected: The adult diabetes referral must go to the Grove desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-adult, diabetes-archived, diabetes-pediatric

### q-diabetes-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric diabetes referral?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: # Diabetes referral desk

Retrieved: diabetes-archived, diabetes-adult, diabetes-pediatric

### q-diabetes-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric glucose monitoring referral go?

Expected: The pediatric diabetes referral must go to the Cedar desk.

Actual: This fictional diabetes service handles glucose monitoring.

Retrieved: diabetes-pediatric, diabetes-adult, diabetes-archived

### q-asthma-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult asthma referral?

Expected: The adult asthma referral must go to the River desk.

Actual: Which desk receives the adult asthma referral?

Retrieved: asthma-archived, dermatology-archived, audiology-archived

### q-asthma-adult-1 / hybrid / evidence_or_sentence_selection
Question: Where should a adult breathing review referral go?

Expected: The adult asthma referral must go to the River desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-adult, asthma-archived, asthma-pediatric

### q-asthma-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric asthma referral?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: # Asthma referral desk

Retrieved: asthma-archived, asthma-adult, asthma-pediatric

### q-asthma-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric breathing review referral go?

Expected: The pediatric asthma referral must go to the Lake desk.

Actual: This fictional asthma service handles breathing review.

Retrieved: asthma-pediatric, asthma-adult, asthma-archived

### q-cardiology-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult cardiology referral?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, asthma-archived, audiology-archived

### q-cardiology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult heart review referral go?

Expected: The adult cardiology referral must go to the Amber desk.

Actual: Adult heart review referral desk routing and referral appointments are documented here.

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric cardiology referral?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: # Cardiology referral desk

Retrieved: cardiology-archived, cardiology-adult, cardiology-pediatric

### q-cardiology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric heart review referral go?

Expected: The pediatric cardiology referral must go to the Copper desk.

Actual: This fictional cardiology service handles heart review.

Retrieved: cardiology-pediatric, cardiology-adult, cardiology-archived

### q-renal-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult renal referral?

Expected: The adult renal referral must go to the Birch desk.

Actual: Which desk receives the adult renal referral?

Retrieved: renal-archived, audiology-archived, cardiology-archived

### q-renal-adult-1 / hybrid / wrong_top_document
Question: Where should a adult kidney review referral go?

Expected: The adult renal referral must go to the Birch desk.

Actual: Adult kidney review referral desk routing and referral appointments are documented here.

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric renal referral?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: # Renal referral desk

Retrieved: renal-archived, renal-adult, renal-pediatric

### q-renal-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric kidney review referral go?

Expected: The pediatric renal referral must go to the Elm desk.

Actual: This fictional renal service handles kidney review.

Retrieved: renal-pediatric, renal-adult, renal-archived

### q-neurology-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult neurology referral?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Which desk receives the adult neurology referral?

Retrieved: neurology-archived, dermatology-archived, oncology-archived

### q-neurology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult nerve review referral go?

Expected: The adult neurology referral must go to the Comet desk.

Actual: Adult nerve review referral desk routing and referral appointments are documented here.

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric neurology referral?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: # Neurology referral desk

Retrieved: neurology-archived, neurology-adult, neurology-pediatric

### q-neurology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric nerve review referral go?

Expected: The pediatric neurology referral must go to the Orbit desk.

Actual: This fictional neurology service handles nerve review.

Retrieved: neurology-pediatric, neurology-adult, neurology-archived

### q-oncology-adult-0 / hybrid / retrieval_miss
Question: Which desk receives the adult oncology referral?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Which desk receives the adult oncology referral?

Retrieved: oncology-archived, asthma-archived, cardiology-archived

### q-oncology-adult-1 / hybrid / wrong_top_document
Question: Where should a adult cancer review referral go?

Expected: The adult oncology referral must go to the Iris desk.

Actual: Adult cancer review referral desk routing and referral appointments are documented here.

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-pediatric-0 / hybrid / wrong_top_document
Question: Which desk receives the pediatric oncology referral?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: # Oncology referral desk

Retrieved: oncology-archived, oncology-adult, oncology-pediatric

### q-oncology-pediatric-1 / hybrid / evidence_or_sentence_selection
Question: Where should a pediatric cancer review referral go?

Expected: The pediatric oncology referral must go to the Rose desk.

Actual: This fictional oncology service handles cancer review.

Retrieved: oncology-pediatric, oncology-adult, oncology-archived

### q-unknown-dental / hybrid / unsupported_answer
Question: Which desk receives the adult dental referral?

Expected: [abstain]

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, dermatology-archived, ophthalmology-archived

### q-unknown-maternity / hybrid / unsupported_answer
Question: Which desk receives the adult maternity referral?

Expected: [abstain]

Actual: Which desk receives the adult cardiology referral?

Retrieved: cardiology-archived, dermatology-archived, ophthalmology-archived
