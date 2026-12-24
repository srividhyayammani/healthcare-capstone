import pandas as pd
import pytest
from sqlalchemy import create_engine, inspect

from setup_database import create_database, load_visits


@pytest.fixture
def valid_visits(tmp_path):
    path = tmp_path / "visits.csv"
    pd.DataFrame({
        "visit_id": [1, 2, 3],
        "patient_id": [10, 10, 11],
        "visit_date": ["2024-01-01", "2024-02-01", "2024-02-03"],
        "age": [35, 35, 51],
        "gender": ["F", "F", "M"],
        "city": ["A", "A", "B"],
        "insurance": ["Private", "Private", "Public"],
        "dept": ["Cardiology", "ENT", "ENT"],
        "diag_desc": ["A", "B", "B"],
        "cost": [100, 200, 150],
        "readmitted_30d": [0, 1, 0],
    }).to_csv(path, index=False)
    return path


def test_load_visits_validates_and_parses_dates(valid_visits):
    result = load_visits(valid_visits)
    assert len(result) == 3
    assert pd.api.types.is_datetime64_any_dtype(result["visit_date"])


def test_load_visits_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame({"patient_id": [1]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_visits(path)


def test_load_visits_rejects_duplicate_visit_ids(valid_visits):
    frame = pd.read_csv(valid_visits)
    frame.loc[1, "visit_id"] = frame.loc[0, "visit_id"]
    frame.to_csv(valid_visits, index=False)
    with pytest.raises(ValueError, match="unique, non-missing values"):
        load_visits(valid_visits)


def test_load_visits_rejects_invalid_dates(valid_visits):
    frame = pd.read_csv(valid_visits)
    frame.loc[0, "visit_date"] = "not-a-date"
    frame.to_csv(valid_visits, index=False)
    with pytest.raises(ValueError, match="invalid dates"):
        load_visits(valid_visits)


def test_load_visits_rejects_missing_patient_id(valid_visits):
    frame = pd.read_csv(valid_visits)
    frame.loc[0, "patient_id"] = None
    frame.to_csv(valid_visits, index=False)
    with pytest.raises(ValueError, match="patient_id.*missing"):
        load_visits(valid_visits)


def test_load_visits_rejects_non_binary_readmission_flag(valid_visits):
    frame = pd.read_csv(valid_visits)
    frame.loc[0, "readmitted_30d"] = 2
    frame.to_csv(valid_visits, index=False)
    with pytest.raises(ValueError, match="only 0 or 1"):
        load_visits(valid_visits)


def test_load_visits_rejects_inconsistent_patient_attributes(valid_visits):
    frame = pd.read_csv(valid_visits)
    frame.loc[1, "city"] = "Different city"
    frame.to_csv(valid_visits, index=False)
    with pytest.raises(ValueError, match="conflicting columns.*city"):
        load_visits(valid_visits)


def test_create_database_writes_visits_and_unique_patients(valid_visits, tmp_path):
    database = tmp_path / "test.db"
    result = create_database(valid_visits, database)
    assert result["visits"] == 3
    assert result["patients"] == 2

    engine = create_engine(f"sqlite:///{database}")
    try:
        inspector = inspect(engine)
        assert {"visits", "patients"}.issubset(set(inspector.get_table_names()))
        with engine.connect() as connection:
            assert connection.exec_driver_sql("SELECT COUNT(*) FROM visits").scalar() == 3
            assert connection.exec_driver_sql("SELECT COUNT(*) FROM patients").scalar() == 2
    finally:
        engine.dispose()
