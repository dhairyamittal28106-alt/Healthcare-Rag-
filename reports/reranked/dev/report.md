# reranked: dev

| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| keyword | 0.333 | 1.000 | 1.000 | 1.000 | 0.923 | 1.767 | 2.427 |
| semantic | 0.333 | 1.000 | 1.000 | 1.000 | 0.923 | 4.959 | 11.120 |
| hybrid | 0.333 | 1.000 | 1.000 | 1.000 | 0.923 | 5.773 | 11.534 |

Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.
Each answerable query has one relevant document, so maximum P@3 is 1/3.
Latency includes retrieval and extractive answering, excludes index construction; warm local runs.
API cost is $0; this is not a claim of zero total operating cost.

## Individual failures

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
