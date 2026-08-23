"""Domain-specific exceptions."""


class DomainError(Exception):
    """Base exception for expected ParcelFlow domain rule violations."""


class InvalidShipmentTransitionError(DomainError):
    """Raised when a shipment cannot move to the requested state."""
