from typing import Any

def run_tool(tool:str,data:dict[str,Any])->dict[str,Any]:
    if tool!="workbook_outline":raise ValueError("Unknown tool.")
    subject=str(data.get("subject") or "").strip(); grade=str(data.get("gradeLevel") or "").strip(); topic=str(data.get("topic") or "").strip(); count=int(data.get("questionCount",0))
    if not subject or not grade or not topic:raise ValueError("subject, gradeLevel and topic are required.")
    if count<1 or count>100:raise ValueError("questionCount must be between 1 and 100.")
    sections=[("Warm-up",max(1,count//4)),("Core practice",max(1,count//2)),("Challenge",max(0,count-count//4-count//2))]
    return {"title":f"{subject}: {topic}","gradeLevel":grade,"questionCount":count,"sections":[{"name":n,"count":c} for n,c in sections if c>0],"note":"Outline only; add reviewed question content before assigning to learners."}

def run_analytics(action:str,data:dict[str,Any])->dict[str,Any]:
    if action!="question-blueprint":raise ValueError("Unknown analytics action.")
    count=int(data.get("questionCount",0)); mix=data.get("mix") or {"multipleChoice":40,"shortAnswer":40,"problemSolving":20}
    if count<1 or count>100:raise ValueError("questionCount must be between 1 and 100.")
    total=sum(float(v) for v in mix.values())
    if total<=0:raise ValueError("Question mix must have a positive total.")
    rows={k:round(count*float(v)/total) for k,v in mix.items()}; difference=count-sum(rows.values())
    if rows and difference: rows[next(iter(rows))]+=difference
    return {"questionCount":count,"distribution":rows,"reviewRequired":True}
