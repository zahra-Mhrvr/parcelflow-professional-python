"""Shipment domain model."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from parcelflow.domain.exceptions import InvalidShipmentTransitionError
from parcelflow.domain.value_objects import Address, TrackingNumber


class ShipmentStatus(StrEnum):
    CREATED = "created"
    DISPATCHED = "dispatched"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


@dataclass(slots=True)
class Shipment:
    tracking_number: TrackingNumber
    origin: Address
    destination: Address
    id: UUID = field(default_factory=uuid4)
    status: ShipmentStatus = field(default=ShipmentStatus.CREATED, init=False)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC), init=False)
    dispatched_at: datetime | None = field(default=None, init=False)
    delivered_at: datetime | None = field(default=None, init=False)

    def dispatch(self, occurred_at: datetime | None = None) -> None:
        if self.status is not ShipmentStatus.CREATED:
            raise InvalidShipmentTransitionError(
                f"Shipment cannot be dispatched when its status is {self.status.value}."
            )

        self.status = ShipmentStatus.DISPATCHED
        self.dispatched_at = occurred_at or datetime.now(UTC)

    def mark_in_transit(self) -> None:
        if self.status is not ShipmentStatus.DISPATCHED:
            raise InvalidShipmentTransitionError(
                f"Shipment cannot enter transit when its status is {self.status.value}."
            )

        self.status = ShipmentStatus.IN_TRANSIT

    def deliver(self, occurred_at: datetime | None = None) -> None:
        if self.status is not ShipmentStatus.IN_TRANSIT:
            raise InvalidShipmentTransitionError(
                f"Shipment cannot be delivered when its status is {self.status.value}."
            )

        self.status = ShipmentStatus.DELIVERED
        self.delivered_at = occurred_at or datetime.now(UTC)

    def cancel(self) -> None:
        if self.status in {ShipmentStatus.DELIVERED, ShipmentStatus.CANCELLED}:
            raise InvalidShipmentTransitionError(
                f"Shipment cannot be cancelled when its status is {self.status.value}."
            )

        self.status = ShipmentStatus.CANCELLED
