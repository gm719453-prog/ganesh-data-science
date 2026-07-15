"""
Utility functions for AI Data Analyst Chatbot.
Session management, formatting, logging, and helpers.
"""
import os
import logging
import pandas as pd
import streamlit as st
from datetime import datetime
from pathlib import Path
from config import DATA_DIR

# ── Logging Setup ─────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("AIDataAnalyst")


def init_session_state():
    """Initialize all session state variables with defaults."""
    defaults = {
        "authenticated": False,
        "username": "",
        "user_email": "",
        "uploaded_data": None,
        "cleaned_data": None,
        "chat_history": [],
        "dataset_name": "",
        "dark_mode": True,
        "current_page": "Dashboard",
        "notifications": [],
        "datasets_history": [],
        "analysis_results": {},
        "ml_results": None,
        "processing_log": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def format_number(num):
    """Format large numbers with K/M/B suffixes."""
    if num is None:
        return "N/A"
    if abs(num) >= 1_000_000_000:
        return f"{num / 1_000_000_000:.1f}B"
    if abs(num) >= 1_000_000:
        return f"{num / 1_000_000:.1f}M"
    if abs(num) >= 1_000:
        return f"{num / 1_000:.1f}K"
    return f"{num:,.2f}" if isinstance(num, float) else f"{num:,}"


def format_bytes(size_bytes):
    """Format bytes into human-readable size."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


def add_notification(message: str, ntype: str = "info"):
    """Add a notification to session state."""
    st.session_state.notifications.append({
        "message": message,
        "type": ntype,
        "time": datetime.now().strftime("%H:%M"),
        "read": False,
    })


def get_timestamp():
    """Get a formatted timestamp string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_uploaded_file(uploaded_file, destination=None):
    """Save an uploaded file to the data directory."""
    if destination is None:
        destination = DATA_DIR / uploaded_file.name
    with open(destination, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return destination


def load_dataset(path: str) -> pd.DataFrame:
    """Load a dataset from a file path."""
    if path.endswith(".csv"):
        return pd.read_csv(path)
    return pd.read_excel(path)


def get_dataframe_info(df: pd.DataFrame) -> dict:
    """Get comprehensive dataframe information."""
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "memory": df.memory_usage(deep=True).sum(),
        "dtypes": df.dtypes.value_counts().to_dict(),
        "missing_total": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numeric_cols": list(df.select_dtypes(include=["number"]).columns),
        "categorical_cols": list(df.select_dtypes(include=["object", "category"]).columns),
        "datetime_cols": list(df.select_dtypes(include=["datetime"]).columns),
    }
