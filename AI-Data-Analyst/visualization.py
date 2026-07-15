"""
Visualization module for AI Data Analyst Chatbot.
Generates interactive Plotly charts with premium styling.
"""
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from config import CHART_PALETTE


# ── Premium Plotly Layout ──────────────────────────────────────────────
PREMIUM_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#E8E8F0", size=12),
    title_font=dict(size=18, color="#E8E8F0"),
    legend=dict(
        bgcolor="rgba(30,30,60,0.5)",
        bordercolor="rgba(108,99,255,0.3)",
        borderwidth=1,
        font=dict(size=11),
    ),
    margin=dict(l=40, r=40, t=60, b=40),
    colorway=CHART_PALETTE,
    hoverlabel=dict(bgcolor="rgba(30,30,60,0.9)", font_size=12),
)


def _style(fig):
    """Apply premium styling to a figure."""
    fig.update_layout(**PREMIUM_LAYOUT)
    return fig


class VizManager:
    """Generates all interactive visualizations."""

    @staticmethod
    def preview(df: pd.DataFrame, n: int = 10):
        return df.head(n)

    @staticmethod
    def bar_chart(df, x, y, color=None, title=None):
        title = title or f"{y} by {x}"
        fig = px.bar(df, x=x, y=y, color=color, title=title,
                     color_discrete_sequence=CHART_PALETTE)
        fig.update_traces(marker_line_width=0, opacity=0.9)
        return _style(fig)

    @staticmethod
    def line_chart(df, x, y, color=None, title=None):
        title = title or f"{y} over {x}"
        fig = px.line(df, x=x, y=y, color=color, title=title,
                      color_discrete_sequence=CHART_PALETTE)
        fig.update_traces(line_width=3)
        return _style(fig)

    @staticmethod
    def pie_chart(df, names, values, title=None):
        title = title or f"Distribution of {values} by {names}"
        fig = px.pie(df, names=names, values=values, title=title,
                     color_discrete_sequence=CHART_PALETTE, hole=0.4)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        return _style(fig)

    @staticmethod
    def histogram(df, column, bins=30, title=None):
        title = title or f"Distribution of {column}"
        fig = px.histogram(df, x=column, nbins=bins, title=title,
                           color_discrete_sequence=[CHART_PALETTE[0]])
        fig.update_traces(opacity=0.85, marker_line_width=0)
        return _style(fig)

    @staticmethod
    def scatter_plot(df, x, y, color=None, size=None, title=None):
        title = title or f"{y} vs {x}"
        fig = px.scatter(df, x=x, y=y, color=color, size=size, title=title,
                         color_discrete_sequence=CHART_PALETTE, opacity=0.7)
        return _style(fig)

    @staticmethod
    def box_plot(df, column, title=None):
        title = title or f"Box Plot: {column}"
        fig = px.box(df, y=column, title=title, color_discrete_sequence=[CHART_PALETTE[0]])
        return _style(fig)

    @staticmethod
    def heatmap(df, title="Correlation Heatmap"):
        numeric = df.select_dtypes(include=["number"])
        if numeric.empty:
            fig = go.Figure()
            fig.add_annotation(text="No numeric columns for heatmap", showarrow=False,
                               font=dict(size=16, color="#E8E8F0"))
            return _style(fig)
        corr = numeric.corr()
        fig = px.imshow(
            corr, text_auto=".2f", title=title,
            color_continuous_scale=["#FF6B6B", "#1A1A3E", "#6C63FF"],
            aspect="auto",
        )
        return _style(fig)

    @staticmethod
    def area_chart(df, x, y, title=None):
        title = title or f"{y} over {x}"
        fig = px.area(df, x=x, y=y, title=title,
                      color_discrete_sequence=CHART_PALETTE)
        fig.update_traces(line_width=2, fillcolor="rgba(108,99,255,0.2)")
        return _style(fig)

    @staticmethod
    def bubble_chart(df, x, y, size, color=None, title=None):
        title = title or f"Bubble: {y} vs {x}"
        fig = px.scatter(df, x=x, y=y, size=size, color=color, title=title,
                         color_discrete_sequence=CHART_PALETTE, opacity=0.7)
        return _style(fig)

    @staticmethod
    def distribution_grid(df, max_cols=6):
        """Create a grid of histograms for all numeric columns."""
        numeric_cols = df.select_dtypes(include=["number"]).columns[:max_cols]
        if len(numeric_cols) == 0:
            return None
        n = len(numeric_cols)
        rows = (n + 2) // 3
        fig = make_subplots(rows=rows, cols=min(n, 3),
                            subplot_titles=[str(c) for c in numeric_cols])
        for i, col in enumerate(numeric_cols):
            r, c = divmod(i, 3)
            fig.add_trace(
                go.Histogram(x=df[col], name=col, marker_color=CHART_PALETTE[i % len(CHART_PALETTE)],
                             opacity=0.8, showlegend=False),
                row=r + 1, col=c + 1,
            )
        fig.update_layout(title="Distribution of Numeric Features", height=300 * rows)
        return _style(fig)

    @staticmethod
    def feature_importance_chart(importances: dict, title="Feature Importance"):
        """Bar chart of feature importances from a trained model."""
        sorted_items = sorted(importances.items(), key=lambda x: x[1], reverse=True)
        names = [item[0] for item in sorted_items]
        values = [item[1] for item in sorted_items]
        fig = go.Figure(go.Bar(
            x=values, y=names, orientation="h",
            marker_color=CHART_PALETTE[0], marker_line_width=0,
        ))
        fig.update_layout(title=title, yaxis=dict(autorange="reversed"))
        return _style(fig)

    @staticmethod
    def outlier_box_plots(df, max_cols=8):
        """Create box plots for detecting outliers in numeric columns."""
        numeric_cols = df.select_dtypes(include=["number"]).columns[:max_cols]
        if len(numeric_cols) == 0:
            return None
        fig = go.Figure()
        for i, col in enumerate(numeric_cols):
            fig.add_trace(go.Box(
                y=df[col], name=col,
                marker_color=CHART_PALETTE[i % len(CHART_PALETTE)],
                boxmean="sd",
            ))
        fig.update_layout(title="Outlier Detection (Box Plots)", showlegend=False)
        return _style(fig)

    @staticmethod
    def missing_values_chart(df):
        """Visualize missing values per column."""
        missing = df.isnull().sum()
        missing = missing[missing > 0].sort_values(ascending=True)
        if missing.empty:
            return None
        fig = go.Figure(go.Bar(
            x=missing.values, y=missing.index, orientation="h",
            marker_color="#FF6B6B", marker_line_width=0,
        ))
        fig.update_layout(title="Missing Values by Column")
        return _style(fig)
