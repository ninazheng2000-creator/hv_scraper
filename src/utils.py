"""
Utility functions for the scraper.
"""

import csv
import json
from pathlib import Path

import pandas as pd


def load_zipcodes(filepath: str) -> list[str]:
    """
    Load zip codes from a CSV file.

    Args:
        filepath: Path to CSV file with zip codes

    Returns:
        List of zip code strings
    """
    path = Path(filepath)
    if not path.exists():
        print(f"Warning: {filepath} not found. Using sample zip codes.")
        return ["90210", "10001", "60601"]  # Sample zip codes

    zipcodes = []
    with open(path, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row and row[0].strip().isdigit():
                zipcodes.append(row[0].strip())

    return zipcodes


def save_results(shops: list[dict], filepath: str, format: str = "both") -> None:
    """
    Save scraped shop data to file.

    Args:
        shops: List of shop dictionaries
        filepath: Output file path (without extension for 'both')
        format: 'csv', 'json', or 'both'
    """
    if not shops:
        print("No shops to save.")
        return

    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    if format in ("csv", "both"):
        csv_path = path.with_suffix(".csv")
        df = pd.DataFrame(shops)
        df.to_csv(csv_path, index=False)
        print(f"Saved {len(shops)} shops to {csv_path}")

    if format in ("json", "both"):
        json_path = path.with_suffix(".json")
        with open(json_path, "w") as f:
            json.dump(shops, f, indent=2)
        print(f"Saved {len(shops)} shops to {json_path}")


def clean_phone(phone: str) -> str:
    """Clean and format phone number."""
    digits = "".join(c for c in phone if c.isdigit())
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return phone


def parse_address(full_address: str) -> dict:
    """
    Parse a full address into components.

    Args:
        full_address: Full address string

    Returns:
        Dictionary with address components
    """
    # Basic parsing - may need enhancement based on actual data
    parts = full_address.split(",")

    result = {
        "street": "",
        "city": "",
        "state": "",
        "zipcode": "",
    }

    if len(parts) >= 1:
        result["street"] = parts[0].strip()
    if len(parts) >= 2:
        result["city"] = parts[1].strip()
    if len(parts) >= 3:
        state_zip = parts[2].strip().split()
        if state_zip:
            result["state"] = state_zip[0]
        if len(state_zip) > 1:
            result["zipcode"] = state_zip[1]

    return result
