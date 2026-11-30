# WorkbookPDF domain tool

Workbook outline builder: Generate a structured practice outline using subject, grade, topic, and question count.

Endpoint: `POST /api/tools/execute` with `{"tool": "workbook_outline", "input": {"subject": "Mathematics", "gradeLevel": "Grade 6", "topic": "Fractions", "questionCount": 12}}`. Authenticated workspace token required.
