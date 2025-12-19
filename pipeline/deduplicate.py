from typing import List, Dict
import hashlib


def generate_publication_id(title: str, year: int) -> str:
    """
    Generates a deterministic publication ID
    based on title and year.
    """
    base = f"{title.lower().strip()}_{year}"
    hash_id = hashlib.md5(base.encode()).hexdigest()[:8]
    return f"PUB-{year}-{hash_id}"


def deduplicate_publications(records: List[Dict]) -> List[Dict]:
    """
    Deduplicates publication records and merges
    department information.
    """
    publications = {}

    for record in records:
        title_key = record["title"].lower().strip()
        year = record["year"]
        authors = set(record["authors"])

        # Create a matching key
        match_key = (title_key, year)

        if match_key not in publications:
            publications[match_key] = {
                "publication_id": generate_publication_id(record["title"], year),
                "title": record["title"],
                "authors": set(authors),
                "year": year,
                "venue": record["venue"],
                "departments": set([record["department"]])
            }
        else:
            # Merge authors and departments
            publications[match_key]["authors"].update(authors)
            publications[match_key]["departments"].add(record["department"])

    # Convert sets to lists
    deduplicated = []
    for pub in publications.values():
        deduplicated.append({
            "publication_id": pub["publication_id"],
            "title": pub["title"],
            "authors": sorted(pub["authors"]),
            "year": pub["year"],
            "venue": pub["venue"],
            "departments": sorted(pub["departments"])
        })

    return deduplicated
