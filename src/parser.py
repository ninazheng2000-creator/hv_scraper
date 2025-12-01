"""
HTML parsing utilities for extracting shop data.
"""

from bs4 import BeautifulSoup


def parse_shop_listing(soup: BeautifulSoup) -> list[dict]:
    """
    Parse shop listings from a search results page.

    Args:
        soup: BeautifulSoup object of the page

    Returns:
        List of shop dictionaries
    """
    shops = []

    # TODO: Update selectors based on actual site structure
    # Placeholder selectors - will need to be updated after analyzing the site
    shop_elements = soup.select(".shop-card, .shop-listing, .result-item")

    for element in shop_elements:
        shop = parse_shop_card(element)
        if shop:
            shops.append(shop)

    return shops


def parse_shop_card(element) -> dict | None:
    """
    Parse individual shop card element.

    Args:
        element: BeautifulSoup element for a single shop

    Returns:
        Dictionary with shop details or None if parsing fails
    """
    try:
        # TODO: Update selectors based on actual site structure
        shop = {
            "name": extract_text(element, ".shop-name, h2, h3"),
            "address": extract_text(element, ".address, .location"),
            "city": "",
            "state": "",
            "zipcode": "",
            "phone": extract_text(element, ".phone, .tel"),
            "rating": extract_text(element, ".rating, .stars"),
            "review_count": extract_text(element, ".review-count, .reviews"),
            "services": [],
            "url": extract_href(element, "a"),
        }
        return shop
    except Exception as e:
        print(f"Error parsing shop card: {e}")
        return None


def extract_text(element, selector: str) -> str:
    """Extract text from element using CSS selector."""
    found = element.select_one(selector)
    return found.get_text(strip=True) if found else ""


def extract_href(element, selector: str) -> str:
    """Extract href attribute from element using CSS selector."""
    found = element.select_one(selector)
    return found.get("href", "") if found else ""
