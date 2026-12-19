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

def create_preprocessor(scale_numeric=True):
    """ Tworzy preprocessor dla cech numerycznych i kategorycznych.
    
    Parametry:
    numeric_features - lista cech numerycznych,
    nominal_features - lista cech nominalnych,
    pay_status_features - lista cech porządkowych,
    scale_numeric - określa czy skalować cechy numeryczne.

    Zwraca:
    Obiekt ColumnTransformer
    """

    numeric_transformer = (
        StandardScaler() if scale_numeric else "passthrough"
    )

    categorical_transformer = OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("nominal", categorical_transformer, nominal_features),
            ("ordinal", OneHotEncoder(handle_unknown="ignore", sparse_output=False),pay_status_features) 
        ],
        remainder="drop"
    )
    return preprocessor