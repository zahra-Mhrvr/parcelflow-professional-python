"""Tests for the shipment domain model."""

from datetime import UTC, datetime

import pytest

from parcelflow.domain.exceptions import InvalidShipmentTransitionError
from parcelflow.domain.shipment import Shipment, ShipmentStatus
from parcelflow.domain.value_objects import Address, TrackingNumber


def create_shipment() -> Shipment:
    return Shipment(
        tracking_number=TrackingNumber("PF-12345678"),
        origin=Address(
            street="100 King Street",
            city="Hamilton",
            postal_code="L8P 1A2",
            country_code="CA",
        ),
        destination=Address(
            street="200 Front Street",
            city="Toronto",
            postal_code="M5V 3J1",
            country_code="CA",
        ),
    )


def test_new_shipment_starts_in_created_status() -> None:
    shipment = create_shipment()

    assert shipment.status is ShipmentStatus.CREATED
    assert shipment.dispatched_at is None
    assert shipment.delivered_at is None


def test_shipment_can_follow_normal_delivery_lifecycle() -> None:
    shipment = create_shipment()
    dispatched_at = datetime(2026, 8, 19, 14, 0, tzinfo=UTC)
    delivered_at = datetime(2026, 8, 20, 16, 30, tzinfo=UTC)

    shipment.dispatch(dispatched_at)
    shipment.mark_in_transit()
    shipment.deliver(delivered_at)

    assert shipment.status is ShipmentStatus.DELIVERED
    assert shipment.dispatched_at == dispatched_at
    assert shipment.delivered_at == delivered_at


def test_created_shipment_cannot_be_delivered_directly() -> None:
    shipment = create_shipment()

    with pytest.raises(InvalidShipmentTransitionError, match="cannot be delivered"):
        shipment.deliver()


def test_delivered_shipment_cannot_be_cancelled() -> None:
    shipment = create_shipment()
    shipment.dispatch()
    shipment.mark_in_transit()
    shipment.deliver()

    with pytest.raises(InvalidShipmentTransitionError, match="cannot be cancelled"):
        shipment.cancel()


def test_created_shipment_can_be_cancelled() -> None:
    shipment = create_shipment()

    shipment.cancel()

    assert shipment.status is ShipmentStatus.CANCELLED
