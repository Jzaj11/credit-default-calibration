from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


numeric_features = [
    "LIMIT_BAL",
    "AGE",
    "BILL_AMT6", "BILL_AMT5", "BILL_AMT4", "BILL_AMT3", "BILL_AMT2", "BILL_AMT1",
    "PAY_AMT6", "PAY_AMT5", "PAY_AMT4", "PAY_AMT3", "PAY_AMT2", "PAY_AMT1"
]

nominal_features = ["SEX", "EDUCATION", "MARRIAGE"]
pay_status_features = ["PAY_6", "PAY_5", "PAY_4", "PAY_3", "PAY_2", "PAY_0"]

categorical_features = nominal_features + pay_status_features

def create_preprocessor(scale_numeric=True, min_frequency=None, exclude_features=None):
    """
    Tworzy preprocessor dla cech numerycznych i kategorycznych.

    Parametry:
    scale_numeric : bool
        Określa, czy standaryzować cechy numeryczne.
    min_frequency : int, float lub None
        Minimalna częstotliwość kategorii przekazywana do OneHotEncoder.
        Rzadsze kategorie są łączone w jedną kategorię.
    exclude_features : list lub None
        Lista cech, które należy wykluczyć z preprocessingu.

    Zwraca:
    ColumnTransformer
        Obiekt wykonujący preprocessing wskazanych grup cech.
    """

    excluded = set(exclude_features or [])
    numeric_cols = [
        col for col in numeric_features
        if col not in excluded
    ]
    nominal_cols = [
        col for col in nominal_features
        if col not in excluded
    ]
    pay_status_cols = [
        col for col in pay_status_features
        if col not in excluded
    ]
    transformers = []
    if numeric_cols:
        numeric_transformer = (
            StandardScaler() if scale_numeric else "passthrough"
        )
        transformers.append(
            ("num", numeric_transformer, numeric_cols)
        )

    if nominal_cols:
        transformers.append(
            (
                "nominal",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False,
                    min_frequency=min_frequency
                ),
                nominal_cols
            )
        )

    if pay_status_cols:
        transformers.append(
            (
                "pay_status",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False,
                    min_frequency=min_frequency
                ),
                pay_status_cols
            )
        )

    return ColumnTransformer(
        transformers=transformers,
        remainder="drop")