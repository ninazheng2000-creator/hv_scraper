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
python -m src.scraper

# Run tests
pytest tests/

# Run a single test
pytest tests/test_scraper.py::test_function_name -v
```

## Architecture

- **src/scraper.py**: Main entry point and scraping orchestration. Handles zip code iteration, request management, and deduplication.
- **src/parser.py**: Parses JSON-LD structured data from pages. Extracts shop details from `<script type="application/ld+json">` tags.
- **src/utils.py**: Helper functions for loading zip codes and saving results to CSV/JSON.
- **data/**: Input files including zip code lists.
- **output/**: Scraped data exports (CSV/JSON).

## Target Website

- **Base URL**: `https://repairpal.com`
- **Search endpoint**: `/auto-repair-near-me`
- **Query parameters**:
  - `repairId=29` - Filter for Electric Vehicle services
  - `zipCode={ZIP}` - 5-digit US zip code

Example URL:
```
https://repairpal.com/auto-repair-near-me?repairId=29&zipCode=11201
```

## Data Structure

Shop data is extracted from JSON-LD (`@type: "AutoRepair"`) with these fields:

| Field | Source |
|-------|--------|
| name | `name` |
| phone | `telephone` (formatted) |
| street_address | `address.streetAddress` |
| city | `address.addressLocality` |
| state | `address.addressRegion` |
| zipcode | `address.postalCode` |
| latitude | `geo.latitude` |
| longitude | `geo.longitude` |
| rating | `aggregateRating.ratingValue` |
| hours | `openingHoursSpecification` (parsed to dict) |
| url | `url` (prefixed with base URL) |

## Key Technical Details

- Uses `requests` for HTTP and `BeautifulSoup` for HTML parsing
- Parses JSON-LD structured data for reliable extraction
- Rate limiting: 1 request per 2 seconds via `ratelimit` decorator
- Deduplication by shop name + street address
- Data exported to both CSV and JSON formats
