"""
Report generation module for AI Data Analyst Chatbot.
Exports PDF reports, Excel files, cleaned datasets, and chart images.
"""
import io
import pandas as pd
import plotly.io as pio
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from pathlib import Path
from datetime import datetime
from config import REPORTS_DIR, CHARTS_DIR


class ReportGenerator:
    """Generates professional PDF and Excel reports."""

    @staticmethod
    def excel_report(df: pd.DataFrame, filename: str) -> Path:
        """Export data to a styled Excel file."""
        path = REPORTS_DIR / filename
        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name="Data", index=False)

            # Add summary sheet
            summary = pd.DataFrame({
                "Metric": ["Total Rows", "Total Columns", "Missing Values", "Duplicates", "Memory Usage"],
                "Value": [
                    len(df), len(df.columns),
                    int(df.isnull().sum().sum()),
                    int(df.duplicated().sum()),
                    f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB",
                ],
            })
            summary.to_excel(writer, sheet_name="Summary", index=False)

            # Stats sheet for numeric columns
            numeric = df.select_dtypes(include=["number"])
            if not numeric.empty:
                numeric.describe().round(2).to_excel(writer, sheet_name="Statistics")

        return path

    @staticmethod
    def pdf_report(df: pd.DataFrame, filename: str, summary_text: str = "",
                   insights: str = "") -> Path:
        """Generate a professional PDF report with styling."""
        path = REPORTS_DIR / filename
        doc = SimpleDocTemplate(str(path), pagesize=A4,
                                leftMargin=50, rightMargin=50,
                                topMargin=50, bottomMargin=50)
        styles = getSampleStyleSheet()

        # Custom styles
        title_style = ParagraphStyle(
            "CustomTitle", parent=styles["Title"],
            fontSize=24, textColor=HexColor("#6C63FF"),
            spaceAfter=20,
        )
        heading_style = ParagraphStyle(
            "CustomHeading", parent=styles["Heading2"],
            fontSize=14, textColor=HexColor("#6C63FF"),
            spaceBefore=16, spaceAfter=8,
        )
        body_style = ParagraphStyle(
            "CustomBody", parent=styles["Normal"],
            fontSize=10, leading=14,
        )

        elements = []

        # Title
        elements.append(Paragraph("🧠 AI Data Analyst Report", title_style))
        elements.append(Paragraph(
            f"Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
            body_style,
        ))
        elements.append(Spacer(1, 20))

        # Dataset Overview
        elements.append(Paragraph("📊 Dataset Overview", heading_style))
        overview_data = [
            ["Metric", "Value"],
            ["Total Rows", f"{len(df):,}"],
            ["Total Columns", str(len(df.columns))],
            ["Missing Values", f"{int(df.isnull().sum().sum()):,}"],
            ["Duplicate Rows", f"{int(df.duplicated().sum()):,}"],
            ["Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB"],
        ]
        t = Table(overview_data, colWidths=[200, 250])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), HexColor("#6C63FF")),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#F8F9FE"), HexColor("#FFFFFF")]),
            ("ALIGN", (1, 0), (1, -1), "RIGHT"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        elements.append(t)
        elements.append(Spacer(1, 16))

        # Column Information
        elements.append(Paragraph("📋 Column Information", heading_style))
        col_data = [["Column", "Type", "Non-Null", "Unique"]]
        for col in df.columns[:20]:
            col_data.append([
                col, str(df[col].dtype),
                str(df[col].notnull().sum()),
                str(df[col].nunique()),
            ])
        t2 = Table(col_data, colWidths=[140, 80, 80, 80])
        t2.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), HexColor("#6C63FF")),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#F8F9FE"), HexColor("#FFFFFF")]),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(t2)
        elements.append(Spacer(1, 16))

        # Summary
        if summary_text:
            elements.append(Paragraph("💡 Summary", heading_style))
            elements.append(Paragraph(summary_text, body_style))
            elements.append(Spacer(1, 12))

        # AI Insights
        if insights:
            elements.append(Paragraph("🧠 AI Insights", heading_style))
            for line in insights.split("\n"):
                if line.strip():
                    elements.append(Paragraph(line.strip(), body_style))
            elements.append(Spacer(1, 12))

        # Statistical Summary
        numeric = df.select_dtypes(include=["number"])
        if not numeric.empty:
            elements.append(Paragraph("📈 Statistical Summary", heading_style))
            desc = numeric.describe().round(2)
            stat_data = [[""] + list(desc.columns[:6])]
            for idx in desc.index:
                row = [idx] + [str(desc.loc[idx, c]) for c in desc.columns[:6]]
                stat_data.append(row)
            t3 = Table(stat_data)
            t3.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), HexColor("#00D4AA")),
                ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]))
            elements.append(t3)

        doc.build(elements)
        return path

    @staticmethod
    def export_cleaned_data(df: pd.DataFrame, filename: str) -> Path:
        """Export cleaned dataset as CSV."""
        path = REPORTS_DIR / filename
        df.to_csv(path, index=False)
        return path

    @staticmethod
    def export_chart_png(fig, filename: str) -> Path:
        """Export a Plotly figure as PNG."""
        path = CHARTS_DIR / filename
        try:
            pio.write_image(fig, str(path), format="png", width=1200, height=600, scale=2)
        except Exception:
            # Fallback: save as HTML if kaleido not installed
            html_path = path.with_suffix(".html")
            fig.write_html(str(html_path))
            return html_path
        return path

    @staticmethod
    def get_download_buffer(df: pd.DataFrame, format: str = "csv") -> io.BytesIO:
        """Get a download buffer for a dataframe."""
        buffer = io.BytesIO()
        if format == "csv":
            df.to_csv(buffer, index=False)
        elif format == "xlsx":
            df.to_excel(buffer, index=False, engine="openpyxl")
        buffer.seek(0)
        return buffer
