"""
HTML parsing utilities for extracting shop data from JSON-LD structured data.
"""

import json
from typing import Any

from bs4 import BeautifulSoup

BASE_URL = "https://repairpal.com"


def parse_json_ld_shops(soup: BeautifulSoup) -> list[dict]:
    """
    Parse shop listings from JSON-LD structured data embedded in the page.

    Args:
        soup: BeautifulSoup object of the page

    Returns:
        List of shop dictionaries with normalized fields
    """
    shops = []

    # Find all JSON-LD script tags
    script_tags = soup.find_all("script", type="application/ld+json")

    for script in script_tags:
        try:
            data = json.loads(script.string)
            shops.extend(extract_shops_from_json_ld(data))
        except (json.JSONDecodeError, TypeError) as e:
            print(f"Error parsing JSON-LD: {e}")
            continue

    return shops


def extract_shops_from_json_ld(data: Any) -> list[dict]:
    """
    Extract shop data from parsed JSON-LD structure.

    Args:
        data: Parsed JSON-LD data (could be dict or list)

    Returns:
        List of normalized shop dictionaries
    """
    shops = []

    if isinstance(data, list):
        for item in data:
            shops.extend(extract_shops_from_json_ld(item))
    elif isinstance(data, dict):
        # Handle @graph structure (contains nested JSON-LD objects)
        if "@graph" in data:
            shops.extend(extract_shops_from_json_ld(data["@graph"]))

        # Check if this is an ItemList containing shops
        elif data.get("@type") == "ItemList":
            items = data.get("itemListElement", [])
            for item in items:
                shop_data = item.get("item", {})
                if shop_data.get("@type") == "AutoRepair":
                    shops.append(normalize_shop_data(shop_data))

        # Check if this is a direct AutoRepair entry
        elif data.get("@type") == "AutoRepair":
            shops.append(normalize_shop_data(data))

    return shops


def normalize_shop_data(shop: dict) -> dict:
    """
    Normalize shop data from JSON-LD format to our standard format.

    Args:
        shop: Raw shop data from JSON-LD

    Returns:
        Normalized shop dictionary
    """
    address = shop.get("address", {})
    geo = shop.get("geo", {})

    # Build the shop URL
    relative_url = shop.get("url", "")
    full_url = f"{BASE_URL}{relative_url}" if relative_url else ""

    return {
        "name": shop.get("name", ""),
        "street_address": address.get("streetAddress", ""),
        "city": address.get("addressLocality", ""),
        "state": address.get("addressRegion", ""),
        "zipcode": address.get("postalCode", ""),
        "latitude": geo.get("latitude"),
        "longitude": geo.get("longitude"),
        "url": full_url,
    }


