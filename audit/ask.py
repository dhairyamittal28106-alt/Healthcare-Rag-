"""Interactive use of the audited revision; does not load evaluation questions."""
import argparse
import json
from pathlib import Path
from raglab.audited import AuditedPipeline


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('question')
    parser.add_argument('--documents', type=Path, default=Path(__file__).parent/'challenge'/'documents')
    parser.add_argument('--strategy', choices=['keyword','semantic','hybrid'], default='keyword')
    args = parser.parse_args()
    hits, prediction = AuditedPipeline(args.documents).run(args.question,args.strategy)
    print(json.dumps(dict(prediction=prediction,retrieved=[dict(doc_id=c.doc_id,score=s) for c,s in hits]),indent=2))


if __name__ == '__main__':
    main()
