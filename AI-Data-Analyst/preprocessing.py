"""
Data preprocessing module for AI Data Analyst Chatbot.
Handles file loading, cleaning, quality reports, and data profiling.
"""
import pandas as pd
import numpy as np
from utils import logger, format_bytes


class DataProcessor:
    """Comprehensive data processing and cleaning pipeline."""

    @staticmethod
    def load_file(uploaded_file):
        """Load a CSV or Excel file into a DataFrame."""
        try:
            name = uploaded_file.name.lower()
            if name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            elif name.endswith((".xlsx", ".xls")):
                df = pd.read_excel(uploaded_file)
            else:
                raise ValueError(f"Unsupported file format: {name}")
            logger.info(f"Loaded dataset: {uploaded_file.name} ({len(df)} rows, {len(df.columns)} cols)")
            return df
        except Exception as e:
            logger.error(f"Error loading file: {e}")
            raise

    @staticmethod
    def summarize(df: pd.DataFrame) -> dict:
        """Generate a comprehensive dataset summary."""
        numeric_df = df.select_dtypes(include=["number"])
        cat_df = df.select_dtypes(include=["object", "category"])

        summary = {
            "rows": len(df),
            "columns": len(df.columns),
            "numeric_columns": len(numeric_df.columns),
            "categorical_columns": len(cat_df.columns),
            "missing_values": int(df.isnull().sum().sum()),
            "missing_percentage": round(df.isnull().sum().sum() / (df.shape[0] * df.shape[1]) * 100, 2),
            "duplicates": int(df.duplicated().sum()),
            "memory_usage": df.memory_usage(deep=True).sum(),
            "memory_readable": format_bytes(df.memory_usage(deep=True).sum()),
            "dtypes": df.dtypes.astype(str).to_dict(),
        }
        return summary

    @staticmethod
    def clean(df: pd.DataFrame) -> tuple:
        """
        Automatic data cleaning pipeline.
        Returns (cleaned_df, cleaning_log).
        """
        log = []
        cleaned = df.copy()
        original_shape = cleaned.shape

        # 1. Remove exact duplicates
        dup_count = int(cleaned.duplicated().sum())
        if dup_count > 0:
            cleaned = cleaned.drop_duplicates()
            log.append(f"✅ Removed {dup_count} duplicate rows")

        # 2. Replace common null markers
        null_markers = ["", "NA", "na", "N/A", "n/a", "None", "none",
                        "null", "NULL", "NaN", "nan", "-", "--", "?"]
        for col in cleaned.select_dtypes(include=["object"]).columns:
            cleaned[col] = cleaned[col].replace(null_markers, np.nan)
        log.append("✅ Standardized null markers")

        # 3. Remove columns with >90% missing
        threshold = 0.9
        missing_ratios = cleaned.isnull().mean()
        high_missing = missing_ratios[missing_ratios > threshold].index.tolist()
        if high_missing:
            cleaned = cleaned.drop(columns=high_missing)
            log.append(f"✅ Removed {len(high_missing)} columns with >{int(threshold*100)}% missing: {high_missing}")

        # 4. Remove empty rows
        empty_rows = cleaned.isnull().all(axis=1).sum()
        if empty_rows > 0:
            cleaned = cleaned.dropna(how="all")
            log.append(f"✅ Removed {empty_rows} fully empty rows")

        # 5. Fill numeric missing with median
        for col in cleaned.select_dtypes(include=["number"]).columns:
            if cleaned[col].isnull().sum() > 0:
                median_val = cleaned[col].median()
                cleaned[col] = cleaned[col].fillna(median_val)
                log.append(f"✅ Filled missing in '{col}' with median ({median_val:.2f})")

        # 6. Fill categorical missing with mode
        for col in cleaned.select_dtypes(include=["object", "category"]).columns:
            if cleaned[col].isnull().sum() > 0:
                mode_val = cleaned[col].mode()
                if len(mode_val) > 0:
                    cleaned[col] = cleaned[col].fillna(mode_val[0])
                    log.append(f"✅ Filled missing in '{col}' with mode ({mode_val[0]})")

        # 7. Strip whitespace from string columns
        for col in cleaned.select_dtypes(include=["object"]).columns:
            cleaned[col] = cleaned[col].str.strip()

        # 8. Try to convert types
        try:
            cleaned = cleaned.convert_dtypes()
            log.append("✅ Optimized data types")
        except Exception:
            pass

        final_shape = cleaned.shape
        log.append(f"📊 Shape: {original_shape} → {final_shape}")
        log.append(f"💾 Memory saved: {format_bytes(df.memory_usage(deep=True).sum() - cleaned.memory_usage(deep=True).sum())}")

        return cleaned, log

    @staticmethod
    def quality_report(df: pd.DataFrame) -> pd.DataFrame:
        """Generate a data quality report for each column."""
        report = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Non-Null": df.notnull().sum().values,
            "Missing": df.isnull().sum().values,
            "Missing %": (df.isnull().sum() / len(df) * 100).round(2).values,
            "Unique": df.nunique().values,
            "Unique %": (df.nunique() / len(df) * 100).round(2).values,
        })
        return report

    @staticmethod
    def get_column_stats(df: pd.DataFrame, col: str) -> dict:
        """Get detailed statistics for a single column."""
        series = df[col]
        stats = {
            "name": col,
            "dtype": str(series.dtype),
            "count": int(series.count()),
            "missing": int(series.isnull().sum()),
            "unique": int(series.nunique()),
        }
        if pd.api.types.is_numeric_dtype(series):
            stats.update({
                "mean": round(float(series.mean()), 4),
                "median": round(float(series.median()), 4),
                "std": round(float(series.std()), 4),
                "min": float(series.min()),
                "max": float(series.max()),
                "skewness": round(float(series.skew()), 4),
                "kurtosis": round(float(series.kurtosis()), 4),
            })
        elif pd.api.types.is_object_dtype(series):
            top = series.value_counts().head(5)
            stats["top_values"] = top.to_dict()
        return stats

    @staticmethod
    def detect_outliers(df: pd.DataFrame) -> pd.DataFrame:
        """Detect outliers using IQR method for numeric columns."""
        numeric_df = df.select_dtypes(include=["number"])
        outlier_info = []
        for col in numeric_df.columns:
            Q1 = numeric_df[col].quantile(0.25)
            Q3 = numeric_df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower = Q1 - 1.5 * IQR
            upper = Q3 + 1.5 * IQR
            n_outliers = int(((numeric_df[col] < lower) | (numeric_df[col] > upper)).sum())
            outlier_info.append({
                "Column": col,
                "Q1": round(Q1, 2),
                "Q3": round(Q3, 2),
                "IQR": round(IQR, 2),
                "Lower Bound": round(lower, 2),
                "Upper Bound": round(upper, 2),
                "Outliers": n_outliers,
                "Outlier %": round(n_outliers / len(df) * 100, 2),
            })
        return pd.DataFrame(outlier_info)
