# HV Scraper

A Python web scraper for collecting EV (Electric Vehicle) repair shop data from RepairPal.com.

## Overview

This project scrapes RepairPal.com to find auto repair shops that provide Electric Vehicle services across different US zip codes.

## Features

- Scrape EV repair shops by zip code
- Batch processing of multiple zip codes
- Automatic deduplication of shops
- Export data to CSV/JSON formats
- Rate limiting to respect website policies

## Installation

1. Clone the repository:
```bash
git clone https://github.com/ninazheng2000-creator/hv_scraper.git
cd hv_scraper
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```bash
# Activate virtual environment
source venv/bin/activate

# Run the scraper
python -m src.scraper
```

## API Details

### URL Pattern
```
https://repairpal.com/auto-repair-near-me?repairId=29&zipCode={ZIP}
```

### Query Parameters
| Parameter | Value | Description |
|-----------|-------|-------------|
| repairId | 29 | Filter for Electric Vehicle services |
| zipCode | 5-digit | US zip code to search |

### Data Fields Collected
| Field | Type | Description |
|-------|------|-------------|
| name | string | Shop name |
| street_address | string | Street address |
| city | string | City |
| state | string | State abbreviation |
| zipcode | string | Shop's zip code |
| latitude | float | GPS latitude |
| longitude | float | GPS longitude |
| url | string | Full RepairPal URL |

### Data Source
Shop data is extracted from JSON-LD structured data (`<script type="application/ld+json">`) embedded in the page, which provides reliable and well-formatted information.

## Project Structure

```
hv_scraper/
├── src/
│   ├── __init__.py
│   ├── scraper.py      # Main scraping logic
│   ├── parser.py       # JSON-LD parsing utilities
│   └── utils.py        # Helper functions
├── data/
│   └── zipcodes.csv    # Input zip codes
├── output/             # Scraped data output
├── tests/
│   └── test_scraper.py
├── requirements.txt
├── README.md
└── CLAUDE.md
```

## License

MIT License
