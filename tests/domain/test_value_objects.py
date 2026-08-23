"""Tests for shipment-related value objects."""

import pytest

from parcelflow.domain.value_objects import Address, TrackingNumber


def test_tracking_number_normalizes_valid_input() -> None:
    tracking_number = TrackingNumber("  pf-12345678  ")

    assert tracking_number.value == "PF-12345678"
    assert str(tracking_number) == "PF-12345678"


@pytest.mark.parametrize(
    "value",
    ["", "PF-123", "12345678", "PF-ABCDEFGH", "XX-12345678"],
)
def test_tracking_number_rejects_invalid_formats(value: str) -> None:
    with pytest.raises(ValueError):
        TrackingNumber(value)


def test_address_normalizes_its_values() -> None:
    address = Address(
        street=" 100 King Street ",
        city=" Hamilton ",
        postal_code=" l8p 1a2 ",
        country_code=" ca ",
    )

    assert address.street == "100 King Street"
    assert address.city == "Hamilton"
    assert address.postal_code == "L8P 1A2"
    assert address.country_code == "CA"


def test_address_rejects_invalid_country_code() -> None:
    with pytest.raises(ValueError, match="Country code"):
        Address(
            street="100 King Street",
            city="Hamilton",
            postal_code="L8P 1A2",
            country_code="CAN",
        )
