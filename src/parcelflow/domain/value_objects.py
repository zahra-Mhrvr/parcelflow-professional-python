"""Shipment-related value objects."""

import re
from dataclasses import dataclass

_TRACKING_NUMBER_PATTERN = re.compile(r"^PF-\d{8}$")


@dataclass(frozen=True, slots=True)
class TrackingNumber:
    value: str

    def __post_init__(self) -> None:
        normalized_value = self.value.strip().upper()

        if not _TRACKING_NUMBER_PATTERN.fullmatch(normalized_value):
            raise ValueError(
                "Tracking number must use the format PF- followed by exactly eight digits."
            )

        object.__setattr__(self, "value", normalized_value)

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True, slots=True)
class Address:
    street: str
    city: str
    postal_code: str
    country_code: str

    def __post_init__(self) -> None:
        street = self.street.strip()
        city = self.city.strip()
        postal_code = self.postal_code.strip().upper()
        country_code = self.country_code.strip().upper()

        if not street:
            raise ValueError("Street is required.")

        if not city:
            raise ValueError("City is required.")

        if not postal_code:
            raise ValueError("Postal code is required.")

        if len(country_code) != 2 or not country_code.isalpha():
            raise ValueError("Country code must contain exactly two letters.")

        object.__setattr__(self, "street", street)
        object.__setattr__(self, "city", city)
        object.__setattr__(self, "postal_code", postal_code)
        object.__setattr__(self, "country_code", country_code)
