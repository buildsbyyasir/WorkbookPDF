from __future__ import annotations
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from app.domain import run_tool, run_analytics

APP_NAME = "WorkbookPDF Python Service"
app = FastAPI(title=APP_NAME, version="1.0.0", description='Personalized workbook outlines, exercise planning, and printable PDF generation.')

class ExecuteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: str = Field(min_length=1, max_length=80)
    input: dict[str, Any] = Field(default_factory=dict)

class AnalyticsRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    data: dict[str, Any] = Field(default_factory=dict)

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"service": APP_NAME, "tool": "workbook_outline", "analytics": "project-specific"}

@app.post("/api/v1/tools/execute")
def execute_tool(request: ExecuteRequest):
    try:
        return {"tool": request.tool, "result": run_tool(request.tool, request.input)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/analytics/{action}")
def analytics(action: str, request: AnalyticsRequest):
    try:
        return {"action": action, "result": run_analytics(action, request.data)}
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/api/v1/documents/workbook-pdf")
def workbook_pdf(data: dict[str, Any]):
    try:
        from io import BytesIO
        import base64
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        buffer=BytesIO(); pdf=canvas.Canvas(buffer,pagesize=letter); pdf.setTitle("Workbook")
        title=str(data.get("title") or "Practice Workbook")[:100]; pdf.setFont("Helvetica-Bold",18); pdf.drawString(50,740,title)
        pdf.setFont("Helvetica",11); pdf.drawString(50,712,f"Subject: {str(data.get('subject') or '—')[:80]}"); pdf.drawString(50,694,f"Grade: {str(data.get('gradeLevel') or '—')[:40]}")
        y=650
        for i,item in enumerate(data.get("questions",[])[:100],1):
            if y<90: pdf.showPage(); y=740
            pdf.setFont("Helvetica-Bold",10); pdf.drawString(50,y,f"{i}. {str(item.get('prompt') or 'Write your answer below.')[:115]}"); y-=22
            pdf.setFont("Helvetica",9); pdf.drawString(60,y,f"Answer: {('_' * 70)}"); y-=42
        pdf.save(); return {"filename":"workbook.pdf","contentBase64":base64.b64encode(buffer.getvalue()).decode("ascii"),"mediaType":"application/pdf"}
    except Exception as exc:
        raise HTTPException(status_code=422,detail="Could not generate workbook PDF.") from exc
