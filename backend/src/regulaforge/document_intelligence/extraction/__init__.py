"""
Information extraction components: NER, relation extraction, clause detection,
and metadata extraction.
"""

from regulaforge.document_intelligence.extraction.clauses import ClauseDetector, ClauseResult
from regulaforge.document_intelligence.extraction.metadata import MetadataExtractor, MetadataResult
from regulaforge.document_intelligence.extraction.ner import NerEngine, NerResult
from regulaforge.document_intelligence.extraction.relations import RelationExtractor, RelationResult

__all__ = [
    "ClauseDetector",
    "ClauseResult",
    "MetadataExtractor",
    "MetadataResult",
    "NerEngine",
    "NerResult",
    "RelationExtractor",
    "RelationResult",
]
