"""Command-line interface: ``python -m scraper``."""
from __future__ import annotations

import argparse

from scraper.core import extract, save, scrape_quotes


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="scraper", description="Scrape web pages with Scrapling.")
    commands = parser.add_subparsers(dest="command", required=True)

    quotes = commands.add_parser("quotes", help="scrape quotes.toscrape.com (a practice site)")
    quotes.add_argument("--pages", type=int, default=3, help="number of pages to fetch (default 3)")
    quotes.add_argument("--delay", type=float, default=1.0, help="seconds between requests (default 1)")
    quotes.add_argument("--out", default="output/quotes.json", help="output file, .json or .csv")

    grab = commands.add_parser("extract", help="print text matching a CSS selector on any page")
    grab.add_argument("url")
    grab.add_argument("selector", help="CSS selector, e.g. 'h2 a'")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "quotes":
        records = scrape_quotes(args.pages, args.delay)
        path = save(records, args.out)
        print(f"Saved {len(records)} quotes to {path}")
    else:
        for line in extract(args.url, args.selector):
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
