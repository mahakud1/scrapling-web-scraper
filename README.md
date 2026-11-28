# scrapling-web-scraper

A small command-line web scraper built on [Scrapling](https://github.com/D4Vinci/Scrapling), a Python library for fetching and parsing web pages. It scrapes a practice site into JSON or CSV and can pull text from any page with a CSS selector.

## Features

- `quotes`: scrapes several pages of [quotes.toscrape.com](https://quotes.toscrape.com/) (a site built for scraping practice) and saves text, author and tags to `.json` or `.csv`
- `extract`: prints the text of every element matching a CSS selector on any URL
- Polite by default: a configurable delay between requests
- Parsing logic is separate from fetching, so it can be unit tested without network access

## Setup

Python 3.10 or higher.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
# Scrape 3 pages of quotes to output/quotes.json
python -m scraper quotes

# More pages, CSV output, 2 seconds between requests
python -m scraper quotes --pages 5 --delay 2 --out output/quotes.csv

# Print text from any page with a CSS selector
python -m scraper extract https://quotes.toscrape.com/ "small.author"
```

Example record:

```json
{ "text": "“The world as we have created it is a process of our thinking…”", "author": "Albert Einstein", "tags": ["change", "deep-thoughts", "thinking", "world"] }
```

## Tests

```bash
pytest
```

## Project structure

```text
scrapling-web-scraper/
├── scraper/
│   ├── core.py      # fetching, parsing and saving
│   ├── cli.py       # argparse commands
│   └── __main__.py  # python -m scraper
├── tests/           # parser and output tests (offline)
├── output/          # scraped files are written here (git-ignored)
└── requirements.txt
```

## Scraping responsibly

Only scrape sites you have permission to scrape. Check a site's terms of service and `robots.txt`, keep request rates low, and do not collect personal data. The `quotes` command targets a site created for practice.

## Built with

[Scrapling](https://github.com/D4Vinci/Scrapling) by Karim Shoair (see its repository for its license).
