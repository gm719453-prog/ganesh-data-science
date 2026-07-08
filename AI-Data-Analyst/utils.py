import os
import pandas as pd


def save_uploaded_file(uploaded_file, destination):
    with open(destination, "wb") as f:
        f.write(uploaded_file.getbuffer())


def load_dataset(path: str) -> pd.DataFrame:
    if path.endswith(".csv"):
        return pd.read_csv(path)
    return pd.read_excel(path)
