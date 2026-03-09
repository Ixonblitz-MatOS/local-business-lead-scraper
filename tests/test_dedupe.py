from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.dedupe import dedupe_leads
from src.models import BusinessLead


def test_dedupe_leads_removes_duplicates() -> None:
    leads = [
        BusinessLead(name="A", address="X", phone="1"),
        BusinessLead(name="A", address="X", phone="1"),
        BusinessLead(name="B", address="Y", phone="2"),
    ]
    result = dedupe_leads(leads)
    assert len(result) == 2
