"""Normalization utilities for raw business listing records."""

from __future__ import annotations

import re

from .models import BusinessLead
from .scraper import RawListing


PHONE_PATTERN = re.compile(r"[^0-9+]")


def normalize_phone(phone: str) -> str:
    cleaned = PHONE_PATTERN.sub("", phone)
    return cleaned


def normalize_listing(raw: RawListing) -> BusinessLead:
    """Normalize one raw listing into validated lead schema."""
    return BusinessLead(
        name=raw.name.strip(),
        category=raw.category.strip() or None,
        address=raw.address.strip() or None,
        phone=normalize_phone(raw.phone),
        website=raw.website,
        rating=raw.rating,
        reviews=raw.reviews,
        source_url=raw.source_url,
    )


def normalize_batch(raw_listings: list[RawListing]) -> list[BusinessLead]:
    return [normalize_listing(item) for item in raw_listings if item.name.strip()]
