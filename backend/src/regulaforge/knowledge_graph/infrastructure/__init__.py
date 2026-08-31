"""Infrastructure layer for the Temporal Knowledge Graph.

Contains Neo4j adapter, Cypher queries, and embedding service
implementations. Adapts external systems to the domain ports.

Adapters should be imported directly from their modules:
    from regulaforge.knowledge_graph.infrastructure.neo4j_adapter import Neo4jAdapter
"""

__all__ = [
    "CREATE_CLAUSE_NODE",
    "CREATE_OBLIGATION_NODE",
    "CREATE_REGULATION_NODE",
    "CREATE_RELATIONSHIP",
    "FIND_AFFECTED_ENTITIES",
    "FIND_NEIGHBORHOOD",
    "FIND_PATH",
    "GET_IMPACT_ANALYSIS",
    "GET_TEMPORAL_HISTORY",
    "GET_TEMPORAL_SNAPSHOT",
    "HYBRID_SEARCH",
    "MERGE_NODE",
    "MERGE_RELATIONSHIP",
    "GraphEmbeddingService",
    "Neo4jAdapter",
]
