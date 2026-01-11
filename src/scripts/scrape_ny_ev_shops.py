#!/usr/bin/env python3
"""
Scrape EV repair shops for all NY state zip codes.

Uses the existing scraper infrastructure with rate limiting to query
RepairPal for Electric Vehicle repair shops (repairId=29).
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.scraper import scrape_multiple_zipcodes
from src.utils import save_results


def load_zipcodes_txt(filepath: str) -> list[str]:
    """Load zip codes from a plain text file (one per line)."""
    zipcodes = []
    with open(filepath, 'r') as f:
        for line in f:
            zc = line.strip()
            if zc and zc.isdigit():
                zipcodes.append(zc)
    return zipcodes


def main():
    print("NY State EV Repair Shop Scraper")
    print("=" * 50)
    print("Filter: Electric Vehicle (repairId=29)")
    print("Rate limit: 1 request per 2 seconds")
    print("=" * 50)

    # Load NY zip codes
    zipcode_file = "data/ny_zipcodes.txt"
    zipcodes = load_zipcodes_txt(zipcode_file)
    print(f"Loaded {len(zipcodes)} NY zip codes\n")

    if not zipcodes:
        print("No zip codes found. Exiting.")
        return

    # Scrape all NY zip codes (rate limiting is built into scrape_multiple_zipcodes)
    all_shops = scrape_multiple_zipcodes(zipcodes)

    # Save results
    if all_shops:
        save_results(all_shops, "output/ny_ev_repair_shops")
        print(f"\n{'=' * 50}")
        print(f"Total unique NY EV repair shops found: {len(all_shops)}")
    else:
        print("\nNo shops found.")


if __name__ == "__main__":
    main()
