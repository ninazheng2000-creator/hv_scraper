"""
Tests for the scraper module.
"""

import pytest

from src.utils import clean_phone, parse_address, load_zipcodes


def test_clean_phone_valid():
    assert clean_phone("1234567890") == "(123) 456-7890"
    assert clean_phone("(123) 456-7890") == "(123) 456-7890"
    assert clean_phone("123-456-7890") == "(123) 456-7890"


def test_clean_phone_invalid():
    assert clean_phone("12345") == "12345"
    assert clean_phone("") == ""


def test_parse_address():
    address = "123 Main St, Los Angeles, CA 90210"
    result = parse_address(address)

    assert result["street"] == "123 Main St"
    assert result["city"] == "Los Angeles"
    assert result["state"] == "CA"
    assert result["zipcode"] == "90210"


def test_parse_address_incomplete():
    address = "123 Main St"
    result = parse_address(address)

    assert result["street"] == "123 Main St"
    assert result["city"] == ""


def test_load_zipcodes_missing_file():
    zipcodes = load_zipcodes("nonexistent.csv")
    assert len(zipcodes) == 3  # Should return sample zip codes
