"""Generate a clearly synthetic healthcare visit dataset for local demos.

All records are fictional and generated deterministically. They do not describe
real people, patients, facilities, or clinical events.
"""
from pathlib import Path
import argparse

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "data" / "synthetic" / "healthcare_capstone_synthetic.csv"

CITIES = ["Hyderabad", "Chennai", "Pune", "Jaipur", "Kochi", "Indore"]
DEPARTMENTS = ["Cardiology", "Orthopedics", "Neurology", "ENT", "General Medicine"]
DIAGNOSES = [
    ("D001", "Hypertension"), ("D002", "Type 2 diabetes"),
    ("D003", "Respiratory infection"), ("D004", "Migraine"),
    ("D005", "Joint pain"), ("D006", "Gastritis"),
]
PROCEDURES = ["Consultation", "Blood test", "Imaging", "Routine follow-up"]
INSURANCE = ["Private", "Public", "Self-pay"]


def generate_dataset(rows: int = 8000, patients: int = 1967, seed: int = 42) -> pd.DataFrame:
    """Return deterministic fictional visit records with consistent patient details."""
    if rows < 1 or patients < 1 or patients > rows:
        raise ValueError("Require rows >= patients >= 1.")

    rng = np.random.default_rng(seed)
    patient_ids = np.arange(1, patients + 1)
    demographics = pd.DataFrame({
        "patient_id": patient_ids,
        "age": rng.integers(18, 86, size=patients),
        "gender": rng.choice(["Female", "Male", "Other"], size=patients, p=[0.49, 0.49, 0.02]),
        "city": rng.choice(CITIES, size=patients),
        "insurance": rng.choice(INSURANCE, size=patients, p=[0.48, 0.32, 0.20]),
    })
    visit_patient_ids = np.concatenate([
        patient_ids,
        rng.choice(patient_ids, size=rows - patients, replace=True),
    ])
    rng.shuffle(visit_patient_ids)
    visits = pd.DataFrame({"patient_id": visit_patient_ids}).merge(
        demographics, on="patient_id", how="left", validate="many_to_one"
    )

    diagnosis_indices = rng.integers(0, len(DIAGNOSES), size=rows)
    visits["diag_code"] = [DIAGNOSES[i][0] for i in diagnosis_indices]
    visits["diag_desc"] = [DIAGNOSES[i][1] for i in diagnosis_indices]
    visits["visit_id"] = np.arange(1, rows + 1)
    visits["visit_date"] = pd.Timestamp("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 1095, size=rows), unit="D"
    )
    visits["dept"] = rng.choice(DEPARTMENTS, size=rows)
    visits["procedure"] = rng.choice(PROCEDURES, size=rows)
    visits["length_of_stay"] = rng.integers(0, 9, size=rows)
    visits["cost"] = np.round(rng.uniform(250, 25000, size=rows), 2)
    visits["blood_sugar"] = np.round(rng.normal(112, 24, size=rows).clip(65, 260), 1)
    visits["creatinine"] = np.round(rng.normal(0.95, 0.25, size=rows).clip(0.4, 2.5), 2)
    visits["readmitted_30d"] = rng.choice([0, 1], size=rows, p=[0.88, 0.12])
    visits["no_show"] = rng.choice([0, 1], size=rows, p=[0.93, 0.07])
    visits["outcome"] = rng.choice(
        ["Discharged", "Admitted", "Referred"], size=rows, p=[0.76, 0.18, 0.06]
    )
    return visits.sort_values(["visit_date", "visit_id"]).reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=8000)
    parser.add_argument("--patients", type=int, default=1967)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    frame = generate_dataset(args.rows, args.patients, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False)
    print(f"Created {len(frame):,} fictional visits for {frame['patient_id'].nunique():,} fictional patients.")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()
