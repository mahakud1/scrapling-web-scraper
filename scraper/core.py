"""Scraping logic built on Scrapling."""
from __future__ import annotations

import csv
import json
import time
from pathlib import Path
from typing import Iterable

from scrapling.fetchers import Fetcher
from scrapling.parser import Selector

QUOTES_URL = "https://quotes.toscrape.com/page/{page}/"


def parse_quotes(page: Selector) -> list[dict]:
    """Extract quote records from one page of quotes.toscrape.com."""
    records = []
    for block in page.css(".quote"):
        records.append(
            {
                "text": block.css(".text::text").get(default="").strip(),
                "author": block.css(".author::text").get(default="").strip(),
                "tags": block.css(".tag::text").getall(),
            }
        )
    return records


def scrape_quotes(max_pages: int = 3, delay: float = 1.0) -> list[dict]:
    """Scrape up to ``max_pages`` pages of quotes, pausing ``delay`` seconds between requests."""
    results: list[dict] = []
    for number in range(1, max_pages + 1):
        page = Fetcher.get(QUOTES_URL.format(page=number))
        if page.status != 200:
            break
        records = parse_quotes(page)
        if not records:
            break
        results.extend(records)
        if number < max_pages:
            time.sleep(delay)
    return results


def extract(url: str, selector: str) -> list[str]:
    """Return the text of every element on ``url`` that matches a CSS ``selector``."""
    page = Fetcher.get(url)
    if page.status != 200:
        raise RuntimeError(f"{url} returned HTTP {page.status}")
    return [text.strip() for text in page.css(f"{selector}::text").getall() if text.strip()]


def save(records: Iterable[dict], path: str | Path) -> Path:
    """Write records to ``path`` as .json or .csv (chosen by the file extension)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = list(records)
    if path.suffix == ".csv":
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["text", "author", "tags"])
            writer.writeheader()
            for row in rows:
                writer.writerow({**row, "tags": ", ".join(row["tags"])})
    elif path.suffix == ".json":
        path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    else:
        raise ValueError("output file must end in .json or .csv")
    return path
