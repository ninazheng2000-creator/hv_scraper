#!/usr/bin/env python3
"""
Scrape EV repair shops for all US zip codes from existing data.

Designed for overnight runs - approximately 83 minutes for 2,499 zip codes
at 2 seconds per request.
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
    print("=" * 60)
    print("USA EV Repair Shop Scraper - Full Dataset")
    print("=" * 60)
    print("Filter: Electric Vehicle (repairId=29)")
    print("Rate limit: 1 request per 2 seconds")
    print("=" * 60)

    # Load all US zip codes
    zipcode_file = "data/existing_zipcodes.txt"
    zipcodes = load_zipcodes_txt(zipcode_file)

    estimated_time = len(zipcodes) * 2 / 60  # minutes
    print(f"Loaded {len(zipcodes)} zip codes")
    print(f"Estimated time: ~{estimated_time:.0f} minutes ({estimated_time/60:.1f} hours)")
    print("=" * 60 + "\n")

    if not zipcodes:
        print("No zip codes found. Exiting.")
        return

    # Scrape all zip codes
    all_shops = scrape_multiple_zipcodes(zipcodes)

    # Save results
    if all_shops:
        save_results(all_shops, "output/usa_ev_repair_shops")
        print(f"\n{'=' * 60}")
        print(f"Total unique EV repair shops found: {len(all_shops)}")
        print(f"Results saved to output/usa_ev_repair_shops.csv and .json")
    else:
        print("\nNo shops found.")


if __name__ == "__main__":
    main()
