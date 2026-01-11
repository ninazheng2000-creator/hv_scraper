#!/usr/bin/env python3
"""Extract unique zip codes from RepairPal CSV data."""

import csv

def extract_unique_zipcodes(csv_path: str, output_path: str) -> set:
    """Extract unique zip codes from CSV and save to file."""
    zipcodes = set()

    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            zipcode = row.get('Zip_Code', '').strip()
            if zipcode:
                zipcodes.add(zipcode)

    # Save to file
    with open(output_path, 'w') as f:
        for zc in sorted(zipcodes):
            f.write(f"{zc}\n")

    return zipcodes

if __name__ == '__main__':
    csv_file = 'data/RepairPal_USA.csv'
    output_file = 'data/existing_zipcodes.txt'

    zips = extract_unique_zipcodes(csv_file, output_file)
    print(f"Extracted {len(zips)} unique zip codes to {output_file}")
