"""Scraping stage for local business listings."""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass


@dataclass(slots=True)
class RawListing:
    name: str
    category: str
    address: str
    phone: str
    website: str
    rating: float
    reviews: int
    source_url: str


def scrape_listings(query: str, location: str, limit: int, rate_delay: float, logger: logging.Logger) -> list[RawListing]:
    """Simulate listing collection from map/search pages in a deterministic way."""
    logger.info("Collecting listings for query='%s' location='%s'", query, location)
    sample_pool = [
        RawListing(
            name=f"{query.title()} Pros {idx}",
            category=query.title(),
            address=f"{100 + idx} Market St, {location}",
            phone=f"+1-555-010{idx:02d}",
            website=f"https://example{idx}.com",
            rating=round(3.8 + (idx % 12) * 0.1, 1),
            reviews=15 + idx * 3,
            source_url=f"https://maps.example.com/listing/{idx}",
        )
        for idx in range(1, limit + 1)
    ]

    listings: list[RawListing] = []
    for item in sample_pool:
        listings.append(item)
        time.sleep(rate_delay)

    logger.info("Collected %d raw listings", len(listings))
    return listings
