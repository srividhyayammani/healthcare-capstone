"""Build the local SQLite database used by the healthcare dashboard."""
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "healthcare_capstone.csv"
DB_PATH = ROOT / "healthcare.db"


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

    visits = pd.read_csv(CSV_PATH)
    required = {"patient_id", "age", "gender", "city", "insurance"}
    missing = required.difference(visits.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    engine = create_engine(f"sqlite:///{DB_PATH}")
    with engine.begin() as connection:
        visits.to_sql("visits", connection, index=False, if_exists="replace")
        patients = visits[["patient_id", "age", "gender", "city", "insurance"]].drop_duplicates()
        patients.to_sql("patients", connection, index=False, if_exists="replace")

    print(f"Created {DB_PATH.name} with {len(visits):,} visits and {len(patients):,} patient records.")


if __name__ == "__main__":
    main()
