
import pandas as pd
import pytest

from src.validation import (
    validate_dataset_structure,
    validate_id_and_target
)


def test_validate_dataset_structure_success():
    """Sprawdza poprawną strukturę zbioru danych."""

    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "AGE": [25, 30, 35],
        "default payment next month": [0, 1, 0]
    })

    expected_columns = [
        "ID",
        "AGE",
        "default payment next month"
    ]

    validate_dataset_structure(
        df,
        expected_rows=3,
        expected_columns=expected_columns
    )


def test_validate_dataset_structure_wrong_number_of_rows():
    """Sprawdza wykrywanie nieprawidłowej liczby obserwacji."""

    df = pd.DataFrame({
        "ID": [1, 2],
        "AGE": [25, 30]
    })

    with pytest.raises(ValueError):
        validate_dataset_structure(
            df,
            expected_rows=3,
            expected_columns=["ID", "AGE"]
        )


def test_validate_dataset_structure_wrong_columns():
    """Sprawdza wykrywanie nieprawidłowych kolumn."""

    df = pd.DataFrame({
        "ID": [1, 2],
        "AGE": [25, 30],
        "EXTRA": [0, 1]
    })

    with pytest.raises(ValueError):
        validate_dataset_structure(
            df,
            expected_rows=2,
            expected_columns=["ID", "AGE"]
        )


def test_validate_id_and_target_success():
    """Sprawdza poprawność identyfikatorów i zmiennej docelowej."""

    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "default payment next month": [0, 1, 0]
    })

    validate_id_and_target(
        df,
        target_column="default payment next month"
    )


def test_validate_id_and_target_missing_id():
    """Sprawdza wykrywanie brakujących identyfikatorów."""

    df = pd.DataFrame({
        "ID": [1, None, 3],
        "default payment next month": [0, 1, 0]
    })

    with pytest.raises(ValueError):
        validate_id_and_target(
            df,
            target_column="default payment next month"
        )


def test_validate_id_and_target_duplicate_id():
    """Sprawdza wykrywanie powtórzonych identyfikatorów."""

    df = pd.DataFrame({
        "ID": [1, 1, 3],
        "default payment next month": [0, 1, 0]
    })

    with pytest.raises(ValueError):
        validate_id_and_target(
            df,
            target_column="default payment next month"
        )


def test_validate_id_and_target_invalid_values():
    """Sprawdza wykrywanie wartości spoza zakresu 0 i 1."""

    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "default payment next month": [0, 1, 2]
    })

    with pytest.raises(ValueError):
        validate_id_and_target(
            df,
            target_column="default payment next month"
        )


def test_validate_id_and_target_missing_target():
    """Sprawdza wykrywanie brakujących wartości zmiennej docelowej."""

    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "default payment next month": [0, None, 1]
    })

    with pytest.raises(ValueError):
        validate_id_and_target(
            df,
            target_column="default payment next month"
        )
