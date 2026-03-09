"""Deduplication helpers for business leads."""

from __future__ import annotations

from .models import BusinessLead


def dedupe_leads(leads: list[BusinessLead]) -> list[BusinessLead]:
    """Deduplicate by normalized identity fields."""
    seen: set[tuple[str, str, str]] = set()
    output: list[BusinessLead] = []

    for lead in leads:
        key = (
            lead.name.lower().strip(),
            (lead.address or "").lower().strip(),
            (lead.phone or "").strip(),
        )
        if key in seen:
            continue
        seen.add(key)
        output.append(lead)

    return output
