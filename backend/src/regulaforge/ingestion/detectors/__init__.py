"""
Detection services for document fingerprinting, deduplication, version
tracking, and hash-based integrity verification.

These are domain-agnostic algorithms that operate on document content and
metadata without side effects.  They are used by the pipeline orchestration
layer to make decisions about duplicate avoidance, version bumping, and
integrity enforcement.
"""

from regulaforge.ingestion.detectors.duplicate import (
    DuplicateDetector,
    DuplicateLevel,
    DuplicateResult,
)
from regulaforge.ingestion.detectors.fingerprint import (
    Fingerprint,
    FingerprintDetector,
    SimHashComparator,
)
from regulaforge.ingestion.detectors.hash_verifier import HashAlgorithm, HashVerifier
from regulaforge.ingestion.detectors.version import (
    ChangeType,
    VersionChange,
    VersionDetector,
)

__all__ = [
    "ChangeType",
    "DuplicateDetector",
    "DuplicateLevel",
    "DuplicateResult",
    "Fingerprint",
    "FingerprintDetector",
    "HashAlgorithm",
    "HashVerifier",
    "SimHashComparator",
    "VersionChange",
    "VersionDetector",
]
