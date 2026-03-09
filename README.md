# Local Business Lead Scraper

## Problem Statement
This project extracts local business lead data from listing-style sources and enriches records with website-based contact discovery for outreach and prospecting workflows.

## Features
- Query + location based lead collection pipeline
- Data normalization and validation with typed models
- Record deduplication before enrichment/export
- Website follow-up crawl for email discovery
- CSV/JSON exports for downstream sales operations
- CLI interface for reusable lead generation runs
- Rate control and invalid-record filtering behavior

## Tech Stack
- Python 3.11+
- Requests
- BeautifulSoup4
- Pydantic
- python-dotenv
- Pytest

## Folder Structure
```text
local-business-lead-scraper/
+-- README.md
+-- requirements.txt
+-- .env.example
+-- data/
¦   +-- raw/
¦   +-- processed/
¦   +-- output/
+-- src/
¦   +-- main.py
¦   +-- scraper.py
¦   +-- parser.py
¦   +-- enrich.py
¦   +-- exporters.py
¦   +-- dedupe.py
¦   +-- models.py
+-- tests/
¦   +-- test_parser.py
¦   +-- test_dedupe.py
+-- demo/
    +-- sample_leads.csv
```

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

## Usage
```bash
python -m src.main --query "roofers" --location "Miami, FL" --limit 100 --export csv
python -m src.main --query "dentists" --location "Austin, TX" --limit 60 --export both
```

## Example Output
| name | category | address | phone | website | email |
|---|---|---|---|---|---|
| Acme Roofing | Roofing Contractor | 123 Palm St, Miami, FL | +13055550198 | https://acmeroofing.example | hello@acmeroofing.example |

## Edge Cases Handled
- Missing website (skips enrichment)
- Duplicate listings across pages
- Malformed HTML on business website
- Empty listing fields filtered by parser/model validation
- Request failures during enrichment

## Limitations / Assumptions
- Demo scraping adapter uses deterministic sample collection for portability.
- Real production deployment should integrate a compliant source adapter.
- Email extraction is heuristic and should be validated before outreach.

## Freelance Use Cases
- Local lead generation for agencies
- Competitor intelligence and market mapping
- Prospecting list creation for outbound teams

## What I Would Customize For a Client
- Source-specific selectors/adapters
- Enrichment depth and domain-priority rules
- Export schema for CRM import
- Scheduling and delivery destination

## Production Improvements
- SQLite/Postgres sink
- Async enrichment with concurrency controls
- API wrapper mode
- Contact/about page traversal and ranking
