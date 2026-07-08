import pandas as pd
import numpy as np

class DataProcessor:
    @staticmethod
    def load_file(uploaded_file):
        if uploaded_file.name.endswith(".csv"):
            return pd.read_csv(uploaded_file)
        return pd.read_excel(uploaded_file)

    @staticmethod
    def summarize(df: pd.DataFrame):
        summary = {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "dtypes": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicates": int(df.duplicated().sum()),
            "memory_usage": df.memory_usage(deep=True).sum(),
        }
        return summary

    @staticmethod
    def clean(df: pd.DataFrame):
        cleaned = df.copy()
        cleaned = cleaned.drop_duplicates()
        for col in cleaned.columns:
            if cleaned[col].dtype == object:
                cleaned[col] = cleaned[col].replace(["", "NA", "na", "None", "none"], np.nan)
        cleaned = cleaned.convert_dtypes()
        cleaned = cleaned.dropna(how="all")
        return cleaned

    @staticmethod
    def quality_report(df: pd.DataFrame):
        report = pd.DataFrame({
            "column": df.columns,
            "dtype": df.dtypes.astype(str),
            "non_null": df.notnull().sum().values,
            "missing": df.isnull().sum().values,
            "unique": df.nunique().values,
        })
        report["missing_ratio"] = report["missing"] / len(df)
        return report
