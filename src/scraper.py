"""
Main scraper module for RepairPal.com EV repair shops.
"""

from typing import Optional

import requests
from bs4 import BeautifulSoup
from ratelimit import limits, sleep_and_retry

from .parser import parse_json_ld_shops
from .utils import load_zipcodes, save_results

# Rate limit: 1 request per 2 seconds (respectful crawling)
CALLS_PER_PERIOD = 1
PERIOD_SECONDS = 2

BASE_URL = "https://repairpal.com"
SEARCH_PATH = "/auto-repair-near-me"

# repairId=29 is the filter for Electric Vehicle services
EV_REPAIR_ID = 29


@sleep_and_retry
@limits(calls=CALLS_PER_PERIOD, period=PERIOD_SECONDS)
def fetch_page(url: str, params: Optional[dict] = None) -> Optional[requests.Response]:
    """
    Fetch a page with rate limiting.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        return response
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def scrape_by_zipcode(zipcode: str, repair_id: int | None = EV_REPAIR_ID) -> list[dict]:
    """
    Scrape repair shops for a given zip code.

    Args:
        zipcode: US zip code to search
        repair_id: Optional repair service filter (e.g., 29 for EV). None for all shops.

    Returns:
        List of shop dictionaries with full details
    """
    url = f"{BASE_URL}{SEARCH_PATH}"
    params = {"zipCode": zipcode}
    if repair_id is not None:
        params["repairId"] = repair_id

    response = fetch_page(url, params)
    if not response:
        return []

    soup = BeautifulSoup(response.text, "lxml")
    shops = parse_json_ld_shops(soup)

    # Add the search zip code to each shop for reference
    for shop in shops:
        shop["search_zipcode"] = zipcode

    return shops


def scrape_multiple_zipcodes(zipcodes: list[str], repair_id: int | None = EV_REPAIR_ID) -> list[dict]:
    """
    Scrape repair shops for multiple zip codes.

    Args:
        zipcodes: List of US zip codes to search
        repair_id: Optional repair service filter (e.g., 29 for EV). None for all shops.

    Returns:
        List of unique shop dictionaries (deduplicated by name + address)
    """
    all_shops = []
    seen = set()

    for i, zipcode in enumerate(zipcodes, 1):
        print(f"[{i}/{len(zipcodes)}] Scraping zip code: {zipcode}")
        shops = scrape_by_zipcode(zipcode, repair_id=repair_id)

        for shop in shops:
            # Deduplicate by name + street address
            key = (shop.get("name", ""), shop.get("street_address", ""))
            if key not in seen:
                seen.add(key)
                all_shops.append(shop)
                print(f"  + {shop.get('name')} ({shop.get('city')}, {shop.get('state')})")

        print(f"  Found {len(shops)} shops, {len(all_shops)} unique total")

    return all_shops


def main():
    """
    Main entry point for the scraper.
    """
    print("HV Scraper - EV Repair Shop Data Collection")
    print("=" * 50)
    print(f"Target: {BASE_URL}{SEARCH_PATH}")
    print(f"Filter: Electric Vehicle (repairId={EV_REPAIR_ID})")
    print("=" * 50)

    # Load zip codes from data file
    zipcodes = load_zipcodes("data/zipcodes.csv")
    print(f"Loaded {len(zipcodes)} zip codes\n")

    # Scrape all zip codes
    all_shops = scrape_multiple_zipcodes(zipcodes)

    # Save results
    if all_shops:
        save_results(all_shops, "output/ev_repair_shops")
        print(f"\n{'=' * 50}")
        print(f"Total unique EV repair shops found: {len(all_shops)}")
    else:
        print("\nNo shops found.")


if __name__ == "__main__":
    main()
