"""Run development ablations first; use --test only after freezing pipeline choices."""
import argparse
from pathlib import Path
from raglab.evaluate import evaluate

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--test', action='store_true')
args = parser.parse_args()
variants = ('baseline', 'full') if args.test else ('sections', 'scoped', 'reranked', 'full')
for variant in variants:
    summaries = evaluate(root, variant, split='test' if args.test else 'dev', variant=variant)
    for row in summaries:
        print(variant, row['strategy'], 'MRR', round(row['mrr'], 3),
              'answer exact', round(row['answer_exact'], 3), flush=True)
