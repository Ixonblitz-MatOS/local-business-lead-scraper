from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.parser import normalize_phone
from src.scraper import RawListing
from src.parser import normalize_listing


def test_normalize_phone() -> None:
    assert normalize_phone("(305) 555-0198") == "3055550198"


def test_normalize_listing() -> None:
    raw = RawListing(
        name="Acme Roofing",
        category="Roofing",
        address="123 Main St",
        phone="+1 (305) 555-0198",
        website="https://acme.example",
        rating=4.8,
        reviews=190,
        source_url="https://maps.example/acme",
    )
    lead = normalize_listing(raw)
    assert lead.name == "Acme Roofing"
    assert lead.phone == "+13055550198"
