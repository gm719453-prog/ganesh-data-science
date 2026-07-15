"""
Machine Learning module for AI Data Analyst Chatbot.
Provides training, evaluation, and prediction for common ML models.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    mean_absolute_error, mean_squared_error, r2_score,
    silhouette_score,
)
from utils import logger


class MLEngine:
    """Machine learning model training and evaluation engine."""

    @staticmethod
    def prepare_data(df, target_col, feature_cols=None, test_size=0.2):
        """Prepare data for ML: encode, scale, and split."""
        work_df = df.copy()

        # Select features
        if feature_cols is None:
            feature_cols = [c for c in work_df.columns if c != target_col]

        # Keep only selected columns + target
        work_df = work_df[feature_cols + [target_col]].dropna()

        # Encode categoricals
        encoders = {}
        for col in work_df.select_dtypes(include=["object", "category"]).columns:
            le = LabelEncoder()
            work_df[col] = le.fit_transform(work_df[col].astype(str))
            encoders[col] = le

        X = work_df[feature_cols].values
        y = work_df[target_col].values

        # Scale features
        scaler = StandardScaler()
        X = scaler.fit_transform(X)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )

        return {
            "X_train": X_train, "X_test": X_test,
            "y_train": y_train, "y_test": y_test,
            "feature_names": feature_cols,
            "scaler": scaler, "encoders": encoders,
        }

    @staticmethod
    def train_model(model_name, data, **kwargs):
        """Train a model and return results."""
        X_train = data["X_train"]
        y_train = data["y_train"]
        X_test = data["X_test"]
        y_test = data["y_test"]

        is_classification = False

        if model_name == "linear_regression":
            model = LinearRegression()
        elif model_name == "logistic_regression":
            model = LogisticRegression(max_iter=1000, random_state=42)
            is_classification = True
        elif model_name == "decision_tree":
            unique = len(np.unique(y_train))
            if unique <= 20:
                model = DecisionTreeClassifier(random_state=42, max_depth=kwargs.get("max_depth", 10))
                is_classification = True
            else:
                model = DecisionTreeRegressor(random_state=42, max_depth=kwargs.get("max_depth", 10))
        elif model_name == "random_forest":
            unique = len(np.unique(y_train))
            n_estimators = kwargs.get("n_estimators", 100)
            if unique <= 20:
                model = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
                is_classification = True
            else:
                model = RandomForestRegressor(n_estimators=n_estimators, random_state=42)
        elif model_name == "kmeans":
            n_clusters = kwargs.get("n_clusters", 3)
            model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            model.fit(X_train)
            labels = model.predict(X_test)
            try:
                sil = silhouette_score(X_test, labels)
            except Exception:
                sil = 0.0
            return {
                "model": model,
                "model_type": "clustering",
                "n_clusters": n_clusters,
                "labels": labels,
                "silhouette_score": round(sil, 4),
                "inertia": round(model.inertia_, 2),
            }
        else:
            raise ValueError(f"Unknown model: {model_name}")

        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        # Calculate metrics
        if is_classification:
            avg = "weighted" if len(np.unique(y_test)) > 2 else "binary"
            metrics = {
                "accuracy": round(accuracy_score(y_test, y_pred), 4),
                "precision": round(precision_score(y_test, y_pred, average=avg, zero_division=0), 4),
                "recall": round(recall_score(y_test, y_pred, average=avg, zero_division=0), 4),
                "f1_score": round(f1_score(y_test, y_pred, average=avg, zero_division=0), 4),
            }
        else:
            metrics = {
                "mae": round(mean_absolute_error(y_test, y_pred), 4),
                "mse": round(mean_squared_error(y_test, y_pred), 4),
                "rmse": round(np.sqrt(mean_squared_error(y_test, y_pred)), 4),
                "r2_score": round(r2_score(y_test, y_pred), 4),
            }

        # Feature importance
        importances = {}
        if hasattr(model, "feature_importances_"):
            for name, imp in zip(data["feature_names"], model.feature_importances_):
                importances[name] = round(float(imp), 4)
        elif hasattr(model, "coef_"):
            coefs = model.coef_.flatten() if model.coef_.ndim > 1 else model.coef_
            for name, coef in zip(data["feature_names"], coefs):
                importances[name] = round(float(abs(coef)), 4)

        return {
            "model": model,
            "model_type": "classification" if is_classification else "regression",
            "metrics": metrics,
            "feature_importances": importances,
            "y_test": y_test,
            "y_pred": y_pred,
        }
