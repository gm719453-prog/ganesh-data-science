"""
Configuration module for AI Data Analyst Chatbot.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = BASE_DIR / "charts"
ASSETS_DIR = BASE_DIR / "assets"
DB_PATH = BASE_DIR / "users.db"

for d in [DATA_DIR, REPORTS_DIR, CHARTS_DIR, ASSETS_DIR]:
    d.mkdir(exist_ok=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

APP_NAME = "AI Data Analyst"
APP_VERSION = "2.0.0"
APP_ICON = "🧠"

COLORS = {
    "primary": "#6C63FF",
    "accent": "#00D4AA",
    "warning": "#FFB547",
    "danger": "#FF6B6B",
    "success": "#4ECB71",
}

CHART_PALETTE = [
    "#6C63FF", "#00D4AA", "#FFB547", "#FF6B6B", "#54A0FF",
    "#A78BFA", "#F472B6", "#34D399", "#FBBF24", "#F87171",
]

SUGGESTED_PROMPTS = [
    "📊 Summarize this dataset",
    "📈 What are the key trends?",
    "🔍 Find outliers in the data",
    "💡 Suggest business improvements",
    "📉 Show the correlation between columns",
    "🎯 What is the most important feature?",
    "🔮 Predict future trends",
    "🏆 Which category performs best?",
]

MAX_FILE_SIZE_MB = 200
SUPPORTED_EXTENSIONS = [".csv", ".xlsx", ".xls"]

ML_MODELS = {
    "Linear Regression": "linear_regression",
    "Logistic Regression": "logistic_regression",
    "Decision Tree": "decision_tree",
    "Random Forest": "random_forest",
    "K-Means Clustering": "kmeans",
}

