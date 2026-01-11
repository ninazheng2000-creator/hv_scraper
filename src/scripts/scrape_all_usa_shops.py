#!/usr/bin/env python3
"""
Scrape ALL repair shops (no EV filter) for all US zip codes.

Estimated time: ~83 minutes for 2,499 zip codes at 2 seconds per request.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.scraper import scrape_multiple_zipcodes
from src.scripts.scrape_all_usa import load_zipcodes_txt
from src.utils import save_results


def main():
    print("=" * 60)
    print("USA All Repair Shops Scraper - NO FILTER")
    print("=" * 60)
    print("Filter: NONE (all auto repair shops)")
    print("Rate limit: 1 request per 2 seconds")
    print("=" * 60)

    zipcode_file = "data/existing_zipcodes.txt"
    zipcodes = load_zipcodes_txt(zipcode_file)

    estimated_time = len(zipcodes) * 2 / 60
    print(f"Loaded {len(zipcodes)} zip codes")
    print(f"Estimated time: ~{estimated_time:.0f} minutes ({estimated_time/60:.1f} hours)")
    print("=" * 60 + "\n")

    if not zipcodes:
        print("No zip codes found. Exiting.")
        return

    # Scrape all zip codes with NO filter (repair_id=None)
    all_shops = scrape_multiple_zipcodes(zipcodes, repair_id=None)

    if all_shops:
        save_results(all_shops, "output/usa_all_repair_shops")
        print(f"\n{'=' * 60}")
        print(f"Total unique repair shops found: {len(all_shops)}")
    else:
        print("\nNo shops found.")


if __name__ == "__main__":
    main()
