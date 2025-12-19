import os
from pipeline.ingest import ingest_raw_publications
from pipeline.validate import validate_and_standardize

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    raw_data_dir = os.path.join(BASE_DIR, "data", "raw")

    raw_records = ingest_raw_publications(raw_data_dir)
    clean_records = validate_and_standardize(raw_records)

    print(f"Raw records: {len(raw_records)}")
    print(f"Validated records: {len(clean_records)}")

    for record in clean_records:
        print(record)
