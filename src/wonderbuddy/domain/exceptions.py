class WonderBuddyError(Exception):
    """Base application exception."""

class ProviderNotConfiguredError(WonderBuddyError):
    """Raised when an LLM provider is requested without credentials."""

class ProviderError(WonderBuddyError):
    """Raised for bounded, user-safe provider failures."""

class NotFoundError(WonderBuddyError):
    """Requested application record does not exist."""

class SafetyBlockedError(WonderBuddyError):
    """Input or output failed a safety rule."""
