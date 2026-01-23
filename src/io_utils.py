import pandas as pd

def read_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def get_series(df: pd.DataFrame, col: str):
    if col not in df.columns:
        raise ValueError(f"Coluna '{col}' não encontrada. Colunas disponíveis: {list(df.columns)}")
    return df[col].fillna("").astype(str)
