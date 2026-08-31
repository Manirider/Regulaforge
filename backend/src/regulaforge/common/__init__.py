"""Common utilities, exceptions, validation, and shared types for RegulaForge.

This package provides the foundational building blocks used across all
layers of the application:
  - ``exceptions``: Centralized exception hierarchy
  - ``types``: Shared type aliases and protocols
  - ``validation``: Reusable validation utilities built on Pydantic
  - ``utils``: General-purpose utilities (retry, timing, singletons)
  - ``patterns``: Design pattern helpers (registry, observable, circuit-breaker)
"""

from regulaforge.common.exceptions import (
    AIServiceError,
    AuthenticationError,
    AuthorizationError,
    CircuitBreakerOpenError,
    ConfigurationError,
    ConflictError,
    DuplicateEntityError,
    EntityNotFoundError,
    EventPublishError,
    ExternalServiceError,
    ForbiddenError,
    LLMProviderError,
    NotFoundError,
    RateLimitError,
    RegulaForgeError,
    RepositoryError,
    RetryExhaustedError,
    ServiceUnavailableError,
)
from regulaforge.common.exceptions import (
    ValidationError as AppValidationError,
)

__all__ = [
    "AIServiceError",
    "AppValidationError",
    "AuthenticationError",
    "AuthorizationError",
    "CircuitBreakerOpenError",
    "ConfigurationError",
    "ConflictError",
    "DuplicateEntityError",
    "EntityNotFoundError",
    "EventPublishError",
    "ExternalServiceError",
    "ForbiddenError",
    "LLMProviderError",
    "NotFoundError",
    "RateLimitError",
    "RegulaForgeError",
    "RepositoryError",
    "RetryExhaustedError",
    "ServiceUnavailableError",
]
