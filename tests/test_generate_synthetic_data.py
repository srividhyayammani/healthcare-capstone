import pandas as pd
import pytest

from generate_synthetic_data import generate_dataset


def test_generator_is_reproducible_and_has_expected_shape():
    first = generate_dataset(rows=20, patients=5, seed=7)
    second = generate_dataset(rows=20, patients=5, seed=7)
    pd.testing.assert_frame_equal(first, second)
    assert len(first) == 20
    assert first["patient_id"].nunique() == 5
    assert first["visit_id"].is_unique


def test_patient_attributes_are_consistent_across_visits():
    frame = generate_dataset(rows=40, patients=8, seed=3)
    for column in ["age", "gender", "city", "insurance"]:
        assert frame.groupby("patient_id")[column].nunique().max() == 1


def test_generator_rejects_invalid_dimensions():
    with pytest.raises(ValueError, match="rows >= patients >= 1"):
        generate_dataset(rows=3, patients=4)
