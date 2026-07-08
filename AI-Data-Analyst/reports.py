import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from pathlib import Path

REPORTS_DIR = Path(__file__).parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

class ReportGenerator:
    @staticmethod
    def excel_report(df: pd.DataFrame, filename: str):
        path = REPORTS_DIR / filename
        df.to_excel(path, index=False)
        return path

    @staticmethod
    def pdf_report(df: pd.DataFrame, filename: str, summary: str):
        path = REPORTS_DIR / filename
        c = canvas.Canvas(str(path), pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "AI Data Analyst Report")
        c.setFont("Helvetica", 10)
        c.drawString(72, 700, summary)
        c.save()
        return path
