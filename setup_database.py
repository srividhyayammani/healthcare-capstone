"""Build a validated local SQLite database for the healthcare dashboard."""
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "healthcare_capstone.csv"
DB_PATH = ROOT / "healthcare.db"

REQUIRED_COLUMNS = {
    "patient_id", "age", "gender", "city", "insurance",
    "visit_id", "visit_date", "dept", "diag_desc", "cost",
    "readmitted_30d",
}
PATIENT_COLUMNS = ["age", "gender", "city", "insurance"]


def load_visits(csv_path=CSV_PATH):
    """Load and validate the visit-level CSV before creating database tables."""
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    visits = pd.read_csv(csv_path)
    missing = sorted(REQUIRED_COLUMNS.difference(visits.columns))
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    if visits.empty:
        raise ValueError("Dataset contains no visit records.")

    visits["visit_date"] = pd.to_datetime(visits["visit_date"], errors="coerce")
    if visits["visit_date"].isna().any():
        raise ValueError("Column 'visit_date' contains missing or invalid dates.")

    visits["cost"] = pd.to_numeric(visits["cost"], errors="coerce")
    if visits["cost"].isna().any():
        raise ValueError("Column 'cost' contains missing or non-numeric values.")

    if visits["visit_id"].isna().any():
        raise ValueError("Column 'visit_id' contains missing values.")
    if visits["visit_id"].duplicated().any():
        raise ValueError("Column 'visit_id' must contain unique values.")

    if visits["patient_id"].isna().any():
        raise ValueError("Column 'patient_id' contains missing values.")

    readmission = pd.to_numeric(visits["readmitted_30d"], errors="coerce")
    if readmission.isna().any() or not readmission.isin([0, 1]).all():
        raise ValueError("Column 'readmitted_30d' must contain only 0 or 1.")

    # A patient dimension must not silently select arbitrary demographics
    # when the same patient has conflicting values across visit records.
    conflicts = [
        column for column in PATIENT_COLUMNS
        if visits.groupby("patient_id")[column].nunique(dropna=False).gt(1).any()
    ]
    if conflicts:
        raise ValueError(
            "Patient attributes must be consistent across visits; "
            f"conflicting columns: {conflicts}"
        )

    return visits


def create_database(csv_path=CSV_PATH, db_path=DB_PATH):
    """Create visits and patients tables and return their record counts."""
    visits = load_visits(csv_path)
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    patients = visits[["patient_id", *PATIENT_COLUMNS]].drop_duplicates(
        subset=["patient_id"]
    )

    engine = create_engine(f"sqlite:///{db_path}")
    try:
        with engine.begin() as connection:
            visits.to_sql("visits", connection, index=False, if_exists="replace")
            patients.to_sql("patients", connection, index=False, if_exists="replace")
    finally:
        engine.dispose()

    return {"visits": len(visits), "patients": len(patients), "database": str(db_path)}


def main() -> None:
    result = create_database()
    print(
        f"Created {Path(result['database']).name} with "
        f"{result['visits']:,} visits and {result['patients']:,} unique patients."
    )


if __name__ == "__main__":
    main()
