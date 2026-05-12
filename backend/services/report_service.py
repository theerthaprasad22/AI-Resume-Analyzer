from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import json

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

def create_pdf_report(report):
    path = REPORT_DIR / f"analysis_report_{report.id}.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    y = height - 50
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "AI Resume Analyzer Report")
    y -= 40
    c.setFont("Helvetica", 12)
    lines = [
        f"Report ID: {report.id}",
        f"ATS Score: {report.ats_score}",
        f"Job Match Score: {report.job_match_score}",
        f"Skills: {', '.join(json.loads(report.extracted_skills or '[]'))}",
        f"Matched Keywords: {', '.join(json.loads(report.matched_keywords or '[]')[:15])}",
        f"Missing Keywords: {', '.join(json.loads(report.missing_keywords or '[]')[:15])}",
        "Suggestions:"
    ]
    for line in lines:
        c.drawString(50, y, line[:95]); y -= 22
    for s in json.loads(report.suggestions or '[]'):
        c.drawString(70, y, f"- {s}"[:95]); y -= 20
    c.save()
    return str(path)
