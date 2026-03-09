"""Exporters for lead data."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from .models import BusinessLead


def export_csv(leads: list[BusinessLead], output_path: str | Path) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    rows = [lead.model_dump(mode="json") for lead in leads]
    if not rows:
        return
    headers = list(rows[0].keys())
    with Path(output_path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def export_json(leads: list[BusinessLead], output_path: str | Path) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    payload = [lead.model_dump(mode="json") for lead in leads]
    Path(output_path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
