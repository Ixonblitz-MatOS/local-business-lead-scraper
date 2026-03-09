from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.exporters import export_json
from src.models import BusinessLead


def test_export_json_serializes_httpurl(tmp_path: Path) -> None:
    output = tmp_path / "leads.json"
    leads = [
        BusinessLead(
            name="Acme Roofing",
            website="https://acme.example",
            source_url="https://maps.example/acme",
        )
    ]

    export_json(leads, output)
    payload = json.loads(output.read_text(encoding="utf-8"))

    assert payload[0]["website"] == "https://acme.example/"
    assert payload[0]["source_url"] == "https://maps.example/acme"
