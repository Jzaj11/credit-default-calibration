def validate_dataset_structure(df, expected_rows, expected_columns):
    """
    Validate the basic structure of the input dataset.

    Checks:
    - Expected number of records.
    - Expected column names.
    - Expected number of columns.
    - Expected column order.

    Parameters:
    - df: pandas DataFrame to validate.
    - expected_rows: int, expected number of rows in the DataFrame.
    - expected_columns: list of str, expected column names in the DataFrame.
    
    Raises ValueError if any structural requirement is not met.
    """

    errors = []

    # Check number of records
    if len(df) != expected_rows:
        errors.append(
            f"Expected {expected_rows} records, found {len(df)}."
        )

    # Check missing columns
    missing_columns = [
        col for col in expected_columns
        if col not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )

    # Check unexpected columns
    unexpected_columns = [
        col for col in df.columns
        if col not in expected_columns
    ]

    if unexpected_columns:
        errors.append(
            f"Unexpected columns: {unexpected_columns}"
        )

    # Check column order
    if list(df.columns) != expected_columns:
        errors.append(
            "Column names or their order do not match "
            "the expected dataset structure."
        )

    # Stop execution if any structural requirement fails
    if errors:
        raise ValueError(
            "Dataset structure validation failed:\n- "
            + "\n- ".join(errors)
        )

    print("Dataset structure validation: PASSED")
    print(f"Number of records: {len(df)}")
    print(f"Number of columns: {len(df.columns)}")

def validate_id_and_target(df, target_column):
    """ Validate customer identifiers and target variable values. 
    
    Checks:
    - ID column doesn't contain missing values.
    - ID column contains unique values (no duplicates).
    - Target column doesn't contain missing values and has only binary values (0 and 1).
    
    Parameters:
    - df: pandas DataFrame to validate.
    - target_column: str, name of the target column in the DataFrame.

    Raises ValueError if any validation fails.
    """

    errors = []

    missing_ids = df["ID"].isna().sum()

    if missing_ids > 0:
        errors.append(
            f"ID column contains {missing_ids} missing values."
        )

    duplicate_ids = df["ID"].duplicated().sum()

    if duplicate_ids > 0:
        errors.append(
            f"ID column contains {duplicate_ids} duplicate values."
        )

    missing_targets = df[target_column].isna().sum()

    if missing_targets > 0:
        errors.append(
            f"Target column contains {missing_targets} missing values."
        )

    expected_target_values = {0, 1}
    actual_target_values = set(df[target_column].dropna().unique())

    unexpected_target_values = actual_target_values - expected_target_values

    if unexpected_target_values:
        errors.append(
            f"Target column contains unexpected values: {unexpected_target_values}"
        )

    # Stop execution if any validation fails
    if errors:
        raise ValueError(
            "ID and target validation failed:\n- "
            + "\n- ".join(errors)
        )

    print("ID and target validation: PASSED")
    print(f"Unique customer IDs: {df['ID'].nunique()}")
    print(f"Target values: {sorted(actual_target_values)}")

    print("\nTarget distribution:")
    print(df[target_column].value_counts().sort_index())
