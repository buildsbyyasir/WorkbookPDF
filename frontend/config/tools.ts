export const tools = [
  {
    "key": "workbook_outline",
    "name": "Workbook outline builder",
    "description": "Generate a structured practice outline using subject, grade, topic, and question count.",
    "fields": [
      {
        "key": "subject",
        "label": "Subject",
        "type": "text",
        "default": "Mathematics"
      },
      {
        "key": "gradeLevel",
        "label": "Grade level",
        "type": "text",
        "default": "Grade 6"
      },
      {
        "key": "topic",
        "label": "Topic",
        "type": "text",
        "default": "Fractions"
      },
      {
        "key": "questionCount",
        "label": "Question count",
        "type": "number",
        "default": 12
      }
    ]
  }
] as const;
