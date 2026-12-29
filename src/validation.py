
def validate_dataset_structure(df, expected_rows, expected_columns):
    """
    Weryfikuje podstawową strukturę zbioru danych.

    Sprawdza:
    - Oczekiwaną liczbę obserwacji.
    - Wymagane nazwy kolumn.
    - Oczekiwaną liczbę kolumn.
    - Kolejność kolumn.

    Parametry:
    - df: DataFrame biblioteki pandas podlegający weryfikacji.
    - expected_rows: int, oczekiwana liczba obserwacji.
    - expected_columns: list[str], oczekiwane nazwy kolumn.

    Zgłasza ValueError, jeśli którykolwiek z warunków
    dotyczących struktury zbioru nie zostanie spełniony.
    """

    errors = []

    # Sprawdzenie liczby obserwacji
    if len(df) != expected_rows:
        errors.append(
            f"Oczekiwana liczba obserwacji: {expected_rows}, "
            f"znaleziono: {len(df)}."
        )

    # Sprawdzenie brakujących kolumn
    missing_columns = [
        col for col in expected_columns
        if col not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Brak wymaganych kolumn: {missing_columns}"
        )

    # Sprawdzenie nieoczekiwanych kolumn
    unexpected_columns = [
        col for col in df.columns
        if col not in expected_columns
    ]

    if unexpected_columns:
        errors.append(
            f"Nieoczekiwane kolumny: {unexpected_columns}"
        )

    # Sprawdzenie kolejności kolumn
    if list(df.columns) != expected_columns:
        errors.append(
            "Nazwy kolumn lub ich kolejność nie odpowiadają "
            "oczekiwanej strukturze zbioru danych."
        )

    # Przerwanie działania w przypadku wykrycia błędów
    if errors:
        raise ValueError(
            "Weryfikacja struktury zbioru danych nie powiodła się:\n- "
            + "\n- ".join(errors)
        )

    print("Weryfikacja struktury zbioru danych: OK")
    print(f"Liczba obserwacji: {len(df)}")
    print(f"Liczba kolumn: {len(df.columns)}")


def validate_id_and_target(df, target_column):
    """
    Weryfikuje identyfikatory klientów i wartości zmiennej docelowej.

    Sprawdza:
    - Brak brakujących wartości w kolumnie ID.
    - Unikalność identyfikatorów w kolumnie ID.
    - Brak brakujących wartości w kolumnie docelowej.
    - Występowanie wyłącznie wartości binarnych (0 i 1)
      w kolumnie docelowej.

    Parametry:
    - df: DataFrame biblioteki pandas podlegający weryfikacji.
    - target_column: str, nazwa kolumny ze zmienną docelową.

    Zgłasza ValueError, jeśli którykolwiek z warunków
    weryfikacji nie zostanie spełniony.
    """

    errors = []

    missing_ids = df["ID"].isna().sum()

    if missing_ids > 0:
        errors.append(
            f"Kolumna ID zawiera {missing_ids} brakujących wartości."
        )

    duplicate_ids = df["ID"].duplicated().sum()

    if duplicate_ids > 0:
        errors.append(
            f"Kolumna ID zawiera {duplicate_ids} powtórzonych wartości."
        )

    missing_targets = df[target_column].isna().sum()

    if missing_targets > 0:
        errors.append(
            f"Kolumna docelowa zawiera {missing_targets} brakujących wartości."
        )

    expected_target_values = {0, 1}
    actual_target_values = set(df[target_column].dropna().unique())

    unexpected_target_values = actual_target_values - expected_target_values

    if unexpected_target_values:
        errors.append(
            f"Kolumna docelowa zawiera nieoczekiwane wartości: "
            f"{unexpected_target_values}"
        )

    # Przerwanie działania w przypadku wykrycia błędów
    if errors:
        raise ValueError(
            "Weryfikacja identyfikatorów i zmiennej docelowej "
            "nie powiodła się:\n- "
            + "\n- ".join(errors)
        )

    print("Weryfikacja identyfikatorów i zmiennej docelowej: OK")
    print(f"Liczba unikalnych identyfikatorów klientów: {df['ID'].nunique()}")
    print(f"Wartości zmiennej docelowej: {sorted(actual_target_values)}")

    print("\nRozkład zmiennej docelowej:")
    print(df[target_column].value_counts().sort_index())


import hashlib
from pathlib import Path

def calculate_sha256(file_path, chunk_size=65536):
    """
    Oblicza sumę kontrolną SHA-256 wskazanego pliku.

    Parametry:
    - file_path: ścieżka do pliku.
    - chunk_size: rozmiar odczytywanych fragmentów pliku.

    Zwraca:
    - Sumę kontrolną SHA-256 w postaci ciągu znaków.
    """

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Nie znaleziono pliku: {file_path.name}"
        )

    sha256_hash = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(
            lambda: file.read(chunk_size),
            b""
        ):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()
