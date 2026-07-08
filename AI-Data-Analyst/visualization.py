import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

class VizManager:
    @staticmethod
    def preview(df: pd.DataFrame):
        return df.head(10)

    @staticmethod
    def line_chart(df: pd.DataFrame, x: str, y: str):
        return px.line(df, x=x, y=y, title=f"Line Chart: {y} over {x}")

    @staticmethod
    def bar_chart(df: pd.DataFrame, x: str, y: str):
        return px.bar(df, x=x, y=y, title=f"Bar Chart: {y} by {x}")

    @staticmethod
    def pie_chart(df: pd.DataFrame, names: str, values: str):
        return px.pie(df, names=names, values=values, title=f"Pie Chart: {values} by {names}")

    @staticmethod
    def histogram(df: pd.DataFrame, column: str):
        return px.histogram(df, x=column, title=f"Histogram: {column}")

    @staticmethod
    def scatter_plot(df: pd.DataFrame, x: str, y: str, color: str = None):
        return px.scatter(df, x=x, y=y, color=color, title=f"Scatter: {y} vs {x}")

    @staticmethod
    def box_plot(df: pd.DataFrame, column: str):
        return px.box(df, y=column, title=f"Box Plot: {column}")

    @staticmethod
    def heatmap(df: pd.DataFrame):
        corr = df.select_dtypes(include=["number"]).corr()
        return px.imshow(corr, text_auto=True, title="Correlation Heatmap")
