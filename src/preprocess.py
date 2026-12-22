import pandas as import pd 
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

def create_features(df):
    df = df.copy()

    df["previously_contacted"] = (
        df["pdays"] != -1
    ).astype(int)

    df = df.drop(columns = ["duration"], errors = "ignore")
    return df 

def build_preprocessor(x):
    num_cols = x.select_dtypes(
        include = ["int64", "flote64"]
    ).columns.tolist()

    cat_cols = x.select_dtypes(
        include = ["object"]
    ).columns.tolist()

    num_pipeline = Pipeline([
        ("imputee", SimpleImputer (strategy = "median")),
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer (strategy = "most_frequent")),
        ("encoder", OnHotEncoder (handel_unknown = "ignor"))
    ])

    preprocessor = ColumnTransformer([
        ("num", num_pipeline, num_cols),
        ("cat", cat_pipeline, cat_cols)
    ])

    return preprocessor
