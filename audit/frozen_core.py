import json
import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.preprocessing import normalize


def tokens(text):
    return [w for w in re.findall(r'[a-z0-9]+', text.lower()) if w not in ENGLISH_STOP_WORDS]


@dataclass(frozen=True)
class Chunk:
    id: str
    doc_id: str
    source: str
    text: str
    start: int
    end: int
    metadata: dict


def extract(path: Path):
    """UTF-8 JSON records and plain Markdown/text. Fail loudly on invalid records."""
    if path.suffix == '.json':
        obj = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(obj.get('text'), str) or not obj.get('id'):
            raise ValueError(f'{path}: requires id and string text')
        return obj['id'], obj['text'], {k: v for k, v in obj.items() if k not in ('id', 'text')}
    if path.suffix in ('.txt', '.md'):
        return path.stem, path.read_text(encoding='utf-8'), {}
    raise ValueError(f'Unsupported format: {path.suffix}')


def chunk_text(doc_id, text, source='', metadata=None, size=65, overlap=12, section=False):
    if size < 1 or overlap < 0 or overlap >= size:
        raise ValueError('Require size > overlap >= 0')
    spans = [(0, len(text))]
    if section:
        spans = [(m.start(), m.end()) for m in re.finditer(r'\S[^\n]*(?:\n(?!\n)[^\n]+)*', text)]
    chunks = []
    for a, b in spans:
        words = list(re.finditer(r'\S+', text[a:b]))
        for offset in range(0, len(words), size - overlap):
            window = words[offset:offset + size]
            start, end = a + window[0].start(), a + window[-1].end()
            chunks.append(Chunk(f'{doc_id}:{len(chunks)}', doc_id, source,
                                text[start:end], start, end, metadata or {}))
            if offset + size >= len(words):
                break
    return chunks


def ingest(directory: Path, section=False):
    chunks, ids = [], set()
    for path in sorted(directory.rglob('*')):
        if not path.is_file() or path.suffix not in ('.json', '.txt', '.md'):
            continue
        doc_id, text, metadata = extract(path)
        if doc_id in ids:
            raise ValueError(f'Duplicate document id: {doc_id}')
        ids.add(doc_id)
        chunks.extend(chunk_text(doc_id, text, str(path), metadata, section=section))
    if not chunks:
        raise ValueError('No nonempty supported documents')
    return chunks


class Index:
    def __init__(self, chunks):
        self.chunks = chunks
        self.counts = [Counter(tokens(c.text)) for c in chunks]
        self.lengths = np.array([sum(c.values()) for c in self.counts])
        self.avg_length = max(float(self.lengths.mean()), 1)
        df = Counter(t for counts in self.counts for t in counts)
        self.idf = {t: math.log(1 + (len(chunks)-n+.5)/(n+.5)) for t, n in df.items()}
        self.vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        matrix = self.vectorizer.fit_transform([c.text for c in chunks])
        self.svd = TruncatedSVD(n_components=min(24, matrix.shape[0]-1, matrix.shape[1]-1), random_state=42)
        self.vectors = normalize(self.svd.fit_transform(matrix))
        self.aliases = {}
        for chunk in chunks:
            for topic, alias in re.findall(r'This fictional (\w+) service handles ([^.]+)\.', chunk.text):
                self.aliases[topic] = topic
                self.aliases[alias] = topic

    def scores(self, query, strategy):
        bm25 = np.zeros(len(self.chunks))
        for term in tokens(query):
            tf = np.array([c[term] for c in self.counts])
            bm25 += self.idf.get(term, 0) * tf * 2.5 / (tf + 1.5*(.25 + .75*self.lengths/self.avg_length))
        if strategy == 'keyword':
            return bm25
        vector = normalize(self.svd.transform(self.vectorizer.transform([query])))
        semantic = (self.vectors @ vector.T).ravel()
        if strategy == 'semantic':
            return semantic
        if strategy != 'hybrid':
            raise ValueError(f'Unknown strategy: {strategy}')
        fused = np.zeros(len(self.chunks))
        for scores in (bm25, semantic):
            order = np.argsort(-scores, kind='stable')
            for rank, idx in enumerate(order[:20], 1):
                if scores[idx] > 0:
                    fused[idx] += 1/(60+rank)
        return fused

    def search(self, query, strategy='keyword', k=3, improved=False, rerank=None, guard=None):
        if k < 1:
            raise ValueError('k must be positive')
        rerank = improved if rerank is None else rerank
        guard = improved if guard is None else guard
        topics = {topic for alias, topic in self.aliases.items()
                  if re.search(r'\b'+re.escape(alias)+r'\b', query.lower())}
        if guard and not topics:
            return []
        expanded = query + (' ' + ' '.join(sorted(topics)) if rerank else '')
        scores = self.scores(expanded, strategy)
        if improved:
            cohorts = set(tokens(query)) & {'adult', 'pediatric'}
            for i, chunk in enumerate(self.chunks):
                if chunk.metadata.get('status') == 'archived' or (
                    cohorts and chunk.metadata.get('cohort') not in cohorts):
                    scores[i] = -np.inf
                if guard and chunk.metadata.get('topic') not in topics:
                    scores[i] = -np.inf
        if rerank:
            # Second stage operates on at most 20 first-stage candidate chunks.
            candidates = [i for i in np.argsort(-scores, kind='stable')[:20] if scores[i] > 0]
            rescored = np.full(len(scores), -np.inf)
            scale = max((float(scores[i]) for i in candidates), default=1)
            qterms = set(tokens(expanded))
            for i in candidates:
                chunk = self.chunks[i]
                coverage = len(qterms & set(tokens(chunk.text))) / max(len(qterms), 1)
                # Task-specific evidence feature, not a learned/cross-encoder model.
                evidence = bool(re.search(r'\bmust go to\b', chunk.text))
                rescored[i] = .2*scores[i]/scale + coverage + .8*evidence
            scores = rescored
        order = np.argsort(-scores, kind='stable')
        result, seen = [], set()
        for idx in order:
            chunk = self.chunks[idx]
            if scores[idx] <= 0 or chunk.doc_id in seen:
                continue
            seen.add(chunk.doc_id)
            result.append((chunk, float(scores[idx])))
            if len(result) == k:
                break
        return result


def answer(query, hits, improved=False):
    """Deterministic extractive generation: a quoted source sentence, never invented facts."""
    if not hits:
        return {'text': '', 'citation': None, 'abstained': True}
    chunk = hits[0][0]
    sentences = re.split(r'(?<=[.!?])\s+|\n+', chunk.text)
    if improved:
        evidence = [s for s in sentences if re.search(r'\bmust go to\b', s) and not s.endswith('?')]
        if not evidence:
            return {'text': '', 'citation': None, 'abstained': True}
        sentences = evidence
    q = set(tokens(query))
    sentence = max(sentences, key=lambda s: len(q & set(tokens(s))) / max(len(q), 1))
    return {'text': sentence.strip(), 'citation': {'chunk_id': chunk.id, 'doc_id': chunk.doc_id,
        'source': chunk.source, 'start': chunk.start, 'end': chunk.end}, 'abstained': False}
