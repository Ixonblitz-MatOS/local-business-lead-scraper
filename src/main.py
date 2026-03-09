"""CLI orchestration for local business lead scraper."""

from __future__ import annotations

import argparse
import logging
import os

from dotenv import load_dotenv

from .dedupe import dedupe_leads
from .enrich import enrich_leads
from .exporters import export_csv, export_json
from .models import ScrapeParams
from .parser import normalize_batch
from .scraper import scrape_listings


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("lead_scraper")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)
    return logger


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Local business lead generation scraper")
    parser.add_argument("--query", required=True)
    parser.add_argument("--location", required=True)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--export", choices=["csv", "json", "both"], default="csv")
    parser.add_argument("--output", default="data/output/leads")
    return parser.parse_args()


def main() -> int:
    load_dotenv()
    args = parse_args()
    params = ScrapeParams(query=args.query, location=args.location, limit=args.limit, export=args.export)

    timeout = int(os.getenv("DEFAULT_TIMEOUT", "12"))
    rate_delay = float(os.getenv("RATE_DELAY_SECONDS", "0.25"))
    logger = setup_logger()

    raw = scrape_listings(params.query, params.location, params.limit, rate_delay, logger)
    normalized = normalize_batch(raw)
    deduped = dedupe_leads(normalized)
    enriched = enrich_leads(deduped, timeout=timeout, logger=logger)

    if params.export in {"csv", "both"}:
        export_csv(enriched, f"{args.output}.csv")
    if params.export in {"json", "both"}:
        export_json(enriched, f"{args.output}.json")

    logger.info("Pipeline completed: %d final leads", len(enriched))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
