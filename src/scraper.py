"""
Main scraper module for RepairPal.com EV repair shops.
"""

import time
from typing import Optional

import requests
from bs4 import BeautifulSoup
from ratelimit import limits, sleep_and_retry

from .parser import parse_shop_listing
from .utils import load_zipcodes, save_results

# Rate limit: 1 request per 2 seconds
CALLS_PER_PERIOD = 1
PERIOD_SECONDS = 2

BASE_URL = "https://repairpal.com"


@sleep_and_retry
@limits(calls=CALLS_PER_PERIOD, period=PERIOD_SECONDS)
def fetch_page(url: str, params: Optional[dict] = None) -> Optional[requests.Response]:
    """
    Fetch a page with rate limiting.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        return response
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def scrape_by_zipcode(zipcode: str) -> list[dict]:
    """
    Scrape EV repair shops for a given zip code.

    Args:
        zipcode: US zip code to search

    Returns:
        List of shop dictionaries
    """
    # TODO: Implement actual URL pattern after analyzing repairpal.com
    shops = []

    # Placeholder - actual implementation will depend on site structure
    url = f"{BASE_URL}/shops"
    params = {"zipcode": zipcode, "service": "electric-vehicle"}

    response = fetch_page(url, params)
    if response:
        soup = BeautifulSoup(response.text, "lxml")
        shops = parse_shop_listing(soup)

    return shops


def main():
    """
    Main entry point for the scraper.
    """
    print("HV Scraper - EV Repair Shop Data Collection")
    print("=" * 50)

    # Load zip codes from data file
    zipcodes = load_zipcodes("data/zipcodes.csv")

    all_shops = []
    for zipcode in zipcodes:
        print(f"Scraping zip code: {zipcode}")
        shops = scrape_by_zipcode(zipcode)
        all_shops.extend(shops)
        print(f"  Found {len(shops)} shops")

    # Save results
    save_results(all_shops, "output/ev_repair_shops.csv")
    print(f"\nTotal shops found: {len(all_shops)}")


if __name__ == "__main__":
    main()
