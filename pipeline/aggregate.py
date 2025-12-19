from typing import List, Dict
from collections import defaultdict


def aggregate_publications(publications: List[Dict]) -> Dict[str, List[Dict]]:
    """
    Aggregates deduplicated publications into reporting summaries.
    """
    publications_per_year = defaultdict(int)
    publications_per_department_year = defaultdict(int)

    for pub in publications:
        year = pub["year"]

        # Count per year
        publications_per_year[year] += 1

        # Count per department per year
        for dept in pub["departments"]:
            key = (year, dept)
            publications_per_department_year[key] += 1

    # Convert to list of dicts (reporting-friendly)
    year_summary = [
        {"year": year, "total_publications": count}
        for year, count in sorted(publications_per_year.items())
    ]

    department_year_summary = [
        {
            "year": year,
            "department": dept,
            "total_publications": count
        }
        for (year, dept), count in sorted(publications_per_department_year.items())
    ]

    return {
        "publications_per_year": year_summary,
        "publications_per_department_year": department_year_summary
    }
