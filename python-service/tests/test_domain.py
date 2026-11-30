import pytest
from app.domain import run_tool, run_analytics


def test_workbookpdf_primary_tool():
    result = run_tool("workbook_outline", {"subject":"Mathematics","gradeLevel":"Grade 6","topic":"Fractions","questionCount":12})
    assert isinstance(result, dict)
    assert result


def test_unknown_tool_is_rejected():
    with pytest.raises(ValueError):
        run_tool("unknown-tool", {})


def test_unknown_analytics_is_rejected():
    with pytest.raises(ValueError):
        run_analytics("unknown-action", {})


def test_project_analytics():
    result = run_analytics("question-blueprint", {"questionCount":20,"mix":{"multipleChoice":40,"shortAnswer":40,"problemSolving":20}})
    assert sum(result["distribution"].values()) == 20


def test_pdf_document_generation():
    from fastapi.testclient import TestClient
    from app.main import app
    response = TestClient(app).post("/api/v1/documents/workbook-pdf", json={"invoiceNumber":"INV-001","title":"Demo workbook","employeeName":"Alex","items":[{"description":"Service","quantity":1,"unitPrice":100}],"questions":[{"prompt":"What is 2 + 2?"}]})
    assert response.status_code == 200
    assert response.json()["contentBase64"]
