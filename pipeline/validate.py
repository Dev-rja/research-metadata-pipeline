from typing import List, Dict


REQUIRED_FIELDS = ["title", "authors", "year", "venue", "department"]


def validate_and_standardize(records: List[Dict]) -> List[Dict]:
    """
    Validates raw publication records and converts them
    into canonical, standardized records.
    """
    standardized_records = []

    for record in records:
        # 1. Check required fields
        if not all(field in record and record[field] for field in REQUIRED_FIELDS):
            continue  # skip invalid records

        # 2. Standardize year
        try:
            year = int(record["year"])
        except ValueError:
            continue

        # 3. Standardize authors
        authors_raw = record["authors"]
        authors = [a.strip() for a in authors_raw.replace(";", ",").split(",") if a.strip()]

        # 4. Standardize venue
        venue = standardize_venue(record["venue"])

        standardized_records.append({
            "title": record["title"].strip(),
            "authors": authors,
            "year": year,
            "venue": venue,
            "department": record["department"].strip(),
            "source_file": record["source_file"]
        })

    return standardized_records


def standardize_venue(venue: str) -> str:
    """
    Maps venue abbreviations to standardized names.
    """
    venue_map = {
        "IJCS": "International Journal of Computer Science",
        "International Journal of CS": "International Journal of Computer Science",
        "Cloud Comp Conference": "Cloud Computing Conference",
        "Cloud Computing Conf": "Cloud Computing Conference"
    }

    venue_clean = venue.strip()
    return venue_map.get(venue_clean, venue_clean)
