# full: dev

| Strategy | P@3 | R@3 | MRR@3 | nDCG@3 | Answer exact | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| keyword | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 1.383 | 1.949 |
| semantic | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 4.931 | 6.453 |
| hybrid | 0.333 | 1.000 | 1.000 | 1.000 | 1.000 | 5.134 | 6.821 |

Retrieval metrics exclude unanswerable questions. Answer accuracy includes abstention.
Each answerable query has one relevant document, so maximum P@3 is 1/3.
Latency includes retrieval and extractive answering, excludes index construction; warm local runs.
API cost is $0; this is not a claim of zero total operating cost.

## Individual failures
