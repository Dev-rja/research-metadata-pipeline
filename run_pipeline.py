import os
from pipeline.ingest import ingest_raw_publications
from pipeline.validate import validate_and_standardize
from pipeline.deduplicate import deduplicate_publications
from pipeline.aggregate import aggregate_publications

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    raw_data_dir = os.path.join(BASE_DIR, "data", "raw")

    raw_records = ingest_raw_publications(raw_data_dir)
    clean_records = validate_and_standardize(raw_records)
    publications = deduplicate_publications(clean_records)
    summaries = aggregate_publications(publications)

    print(f"Raw records: {len(raw_records)}")
    print(f"Validated records: {len(clean_records)}")
    print(f"Unique publications: {len(publications)}")

    print("\nPublications per Year:")
    for row in summaries["publications_per_year"]:
        print(row)

    print("\nPublications per Department per Year:")
    for row in summaries["publications_per_department_year"]:
        print(row)
