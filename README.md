# HV Scraper

A Python web scraper for collecting EV (Electric Vehicle) repair shop data from RepairPal.com.

## Overview

This project scrapes RepairPal.com to find auto repair shops that provide Electric Vehicle services across different US zip codes.

## Features

- Scrape EV repair shops by zip code
- Batch processing of multiple zip codes
- Export data to CSV/JSON formats
- Rate limiting to respect website policies

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/hv_scraper.git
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

# Run the scraper (example)
python src/scraper.py --zipcode 90210
```

## Project Structure

```
hv_scraper/
├── src/
│   ├── __init__.py
│   ├── scraper.py      # Main scraping logic
│   ├── parser.py       # HTML parsing utilities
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

## Legal Notice

This scraper is for educational and research purposes. Please review and comply with RepairPal.com's Terms of Service and robots.txt before scraping. Implement appropriate rate limiting and respect the website's policies.

## License

MIT License
