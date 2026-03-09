"""Website enrichment stage for email and social link discovery."""

from __future__ import annotations

import logging
import re
from typing import Iterable

import requests
from bs4 import BeautifulSoup

from .models import BusinessLead


EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
SOCIAL_DOMAINS = ("linkedin.com", "facebook.com", "instagram.com", "x.com")


def _extract_email_and_social(html: str) -> tuple[str | None, list[str]]:
    emails = EMAIL_PATTERN.findall(html)
    soup = BeautifulSoup(html, "html.parser")
    socials: list[str] = []
    for anchor in soup.select("a[href]"):
        href = anchor.get("href", "")
        if any(domain in href for domain in SOCIAL_DOMAINS):
            socials.append(href)
    email = emails[0] if emails else None
    unique_socials = sorted(set(socials))
    return email, unique_socials


def enrich_leads(leads: Iterable[BusinessLead], timeout: int, logger: logging.Logger) -> list[BusinessLead]:
    """Enrich leads using website crawl for contact discovery."""
    enriched: list[BusinessLead] = []
    session = requests.Session()
    headers = {"User-Agent": "local-business-lead-scraper/1.0"}

    for lead in leads:
        if not lead.website:
            enriched.append(lead)
            continue

        try:
            response = session.get(str(lead.website), timeout=timeout, headers=headers)
            response.raise_for_status()
            email, socials = _extract_email_and_social(response.text)
            if email:
                lead.email = email
            if socials:
                lead.category = (lead.category or "") + " | social-links-found"
        except requests.RequestException:
            logger.warning("Enrichment failed for %s", lead.website)

        enriched.append(lead)

    return enriched
