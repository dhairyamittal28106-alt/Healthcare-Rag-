"""Conservative routing-specific revision, developed on diagnostic failures only.

No evaluation imports, query IDs, desk names, or answer labels. All destination facts
come from retrieved source text. This is still a rule-based prototype, not general QA.
"""
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
from .core import Index, ingest, tokens


def phrase_present(phrase, text):
    return bool(re.search(r'\b'+re.escape(phrase)+r'\b', text, flags=re.I))


def normalized_query(query):
    query = re.sub(r'\b(grown-ups?|grown ups?)\b', 'adult', query, flags=re.I)
    return re.sub(r'\b(children|child)\b', 'pediatric', query, flags=re.I)


def routing_evidence(chunk):
    records = []
    for m in re.finditer(r'[^.!?\n]+[.!?]?', chunk.text):
        sentence = m.group().strip()
        if sentence.endswith('?') or not re.search(r'\breferrals?\b', sentence, re.I):
            continue
        if not re.search(r'\b(go|send|sent|deliver|direct|accepted|accepts|received|destination|use)\b', sentence, re.I):
            continue
        # Remove explicitly negated alternatives from the asserted fact, not the citation.
        positive = re.split(r',?\s+(?:instead of|not the)\b', sentence, flags=re.I)[0].rstrip(' ,.')
        desks = re.findall(r'\b[A-Z][a-z]+ desk\b', positive)
        if len(set(desks)) != 1:
            continue
        records.append(dict(destination=desks[0], quote=sentence,
            exception=bool(re.search(r'\b(transferred|repeat)\b', sentence, re.I)),
            citation=dict(doc_id=chunk.doc_id, chunk_id=chunk.id, source=chunk.source,
                          start=chunk.start, end=chunk.end, quote=sentence)))
    return records


class AuditedPipeline:
    def __init__(self, directory: Path):
        chunks = ingest(directory, section=True)
        self.index = Index(chunks)
        self.aliases = defaultdict(set)
        self.info = {}
        for chunk in chunks:
            topic = chunk.metadata.get('topic')
            if topic:
                self.aliases[topic].add(topic)
                for alias in chunk.metadata.get('aliases', []):
                    self.aliases[alias].add(topic)
        # Backward-compatible corpus-derived aliases, without requiring this prose format.
        for alias, topic in self.index.aliases.items():
            self.aliases[alias].add(topic)
        by_document = defaultdict(list)
        for c in chunks:
            by_document[c.doc_id].append(c)
        for doc_id, parts in by_document.items():
            heading = parts[0].text.split('\n')[0]
            site = re.search(r'\b([A-Z][a-z]+) campus\b', heading)
            text = ' '.join(p.text for p in parts)
            self.info[doc_id] = dict(site=site.group(1).lower() if site else None,
                                      years=set(re.findall(r'\b(?:19|20)\d{2}\b', text)))

    def retrieve(self, query, strategy, k=5):
        normalized = normalized_query(query)
        topics = {t for alias, matches in self.aliases.items() if phrase_present(alias, normalized) for t in matches}
        cohorts = set(tokens(normalized)) & {'adult','pediatric'}
        sites = {d['site'] for d in self.info.values() if d['site'] and phrase_present(d['site']+' campus', normalized)}
        years = set(re.findall(r'\b(?:19|20)\d{2}\b', normalized))
        expanded = normalized + ' ' + ' '.join(sorted(topics))
        scores = self.index.scores(expanded, strategy)
        for i, chunk in enumerate(self.index.chunks):
            meta, info = chunk.metadata, self.info[chunk.doc_id]
            applicable = (not topics or meta.get('topic') in topics)
            applicable &= (not cohorts or meta.get('cohort') in cohorts)
            applicable &= (not sites or info['site'] in sites)
            applicable &= (bool(years & info['years']) if years else meta.get('status') != 'archived')
            if not applicable:
                scores[i] = -np.inf
        candidates = [i for i in np.argsort(-scores, kind='stable')[:20] if scores[i] > 0]
        rescored = np.full(len(scores), -np.inf)
        scale = max((scores[i] for i in candidates), default=1)
        for i in candidates:
            c = self.index.chunks[i]
            evidence = routing_evidence(c)
            coverage = len(set(tokens(expanded)) & set(tokens(c.text)))/max(len(set(tokens(expanded))),1)
            rescored[i] = .2*scores[i]/scale + coverage + .8*bool(evidence)
        hits, seen = [], set()
        for i in np.argsort(-rescored, kind='stable'):
            chunk = self.index.chunks[i]
            if rescored[i] <= 0 or chunk.doc_id in seen:
                continue
            hits.append((chunk, float(rescored[i])))
            seen.add(chunk.doc_id)
            if len(hits) == k:
                break
        return hits, dict(query=normalized, topics=topics, cohorts=cohorts, sites=sites, years=years)

    def decide(self, hits, scope):
        def abstain(reason):
            return dict(action='abstain', text='', citations=[], reason=reason)
        query = scope['query']
        if len(scope['topics']) != 1:
            return abstain('Unknown or multiple services; multi-service synthesis is unsupported.')
        intent = re.search(r'\b(where|destination|destinations|desk|desks)\b|\bwho (takes|accepts|receives)\b|which reception', query, re.I)
        if not intent or not re.search(r'\breferrals?\b', query, re.I):
            return abstain('No supported routing intent; this system cannot answer other service questions.')
        records = []
        for chunk, _ in hits[:3]:
            for evidence in routing_evidence(chunk):
                trigger = re.search(r'\b(transferred|repeat)\b', query, re.I)
                if evidence['exception'] != bool(trigger):
                    continue
                records.append(dict(evidence, cohort=chunk.metadata.get('cohort'),
                                    site=self.info[chunk.doc_id]['site']))
        if not records:
            return abstain('No explicit routing assertion in retrieved evidence.')
        destinations = {r['destination'] for r in records}
        cohorts = {r['cohort'] for r in records}
        sites = {r['site'] for r in records if r['site']}
        citations = [r['citation'] for r in records]
        if len(destinations) > 1 and len(cohorts) > 1 and len(scope['cohorts']) != 1:
            return dict(action='clarify', text='Is this an adult or pediatric referral?', citations=citations)
        if len(destinations) > 1 and len(sites) > 1 and not scope['sites']:
            return dict(action='clarify', text='Which campus should handle the referral?', citations=citations)
        if len(destinations) > 1:
            return dict(action='conflict', text='Applicable documents disagree; the destination cannot be resolved from the available evidence.', citations=citations)
        record = records[0]
        return dict(action='answer', text=f"Route the referral to the {record['destination']}.",
                    citations=[record['citation']])

    def run(self, query, strategy='keyword'):
        hits, scope = self.retrieve(query, strategy)
        return hits, self.decide(hits, scope)
