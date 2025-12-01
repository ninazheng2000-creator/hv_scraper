# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

HV Scraper is a Python web scraper that collects EV (Electric Vehicle) repair shop data from RepairPal.com by querying different US zip codes.

## Commands

```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python src/scraper.py

# Run tests
pytest tests/

# Run a single test
pytest tests/test_scraper.py::test_function_name -v
```

## Architecture

- **src/scraper.py**: Main entry point and scraping orchestration. Handles zip code iteration and request management.
- **src/parser.py**: BeautifulSoup-based HTML parsing. Extracts shop details (name, address, phone, services, ratings).
- **src/utils.py**: Helper functions for rate limiting, data validation, and file I/O.
- **data/**: Input files including zip code lists.
- **output/**: Scraped data exports (CSV/JSON).

## Key Technical Details

- Uses `requests` for HTTP and `BeautifulSoup` for parsing
- `httpx` available for async requests if needed
- Rate limiting implemented to avoid overwhelming the target server
- Data exported to both CSV and JSON formats

## Target Website

- Base URL: https://repairpal.com
- Search pattern: Query by zip code filtering for EV services
- Respect robots.txt and implement delays between requests
