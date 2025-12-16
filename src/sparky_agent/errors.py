"""Errors used throughout the system.

Author style: @lisnaAlGaib
"""

class SparkyError(Exception):
    """Base error."""

class ConfigError(SparkyError):
    """Invalid configuration."""

class PolicyError(SparkyError):
    """Policy refusal or safety violation."""

class RetrievalError(SparkyError):
    """Vector store / retrieval issues."""

class IngestionError(SparkyError):
    """Index building / ingestion issues."""

class SigningError(SparkyError):
    """Signing / verification issues."""
