import argparse
import json
from pathlib import Path
from .data import generate
from .core import Index, ingest, answer
from .evaluate import evaluate


def main():
    parser = argparse.ArgumentParser(description='Synthetic healthcare document RAG laboratory')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('generate')
    bench = sub.add_parser('evaluate')
    bench.add_argument('--label', default='baseline')
    bench.add_argument('--improved', action='store_true')
    bench.add_argument('--split', choices=['dev', 'test'], default='dev')
    bench.add_argument('--repeats', type=int, default=7)
    bench.add_argument('--variant', choices=['baseline','sections','scoped','reranked','full'])
    ask = sub.add_parser('ask')
    ask.add_argument('question')
    ask.add_argument('--strategy', choices=['keyword','semantic','hybrid'], default='hybrid')
    ask.add_argument('--improved', action='store_true')
    args = parser.parse_args()
    if args.command == 'generate':
        print(dict(zip(['documents', 'questions'], generate(args.root))))
    elif args.command == 'evaluate':
        print(json.dumps(evaluate(args.root, args.label, args.improved, args.split, args.repeats, args.variant), indent=2))
    else:
        index = Index(ingest(args.root/'data'/'documents', section=args.improved))
        hits = index.search(args.question, args.strategy, improved=args.improved)
        print(json.dumps(dict(answer=answer(args.question, hits, improved=args.improved),
            hits=[dict(chunk_id=c.id, score=s, text=c.text) for c,s in hits]), indent=2))


if __name__ == '__main__':
    main()
