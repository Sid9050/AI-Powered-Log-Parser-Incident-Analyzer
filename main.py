from fastapi import FastAPI, UploadFile
from parser import parse_logs
from incident_engine import process
from db import insert_incident, get_incident

app = FastAPI()

@app.post("/analyze")
async def analyze_logs(file: UploadFile):
    data = await file.read()
    raw = data.decode()

    parsed = parse_logs(raw)
    incident = process(parsed)

    if not incident:
        return {
            "total_logs": len(parsed),
            "errors": 0,
            "status": "No incident detected"
        }
    try:
        incident_id = insert_incident(incident)
    except Exception as e:
        print(e)

    return {
        "total_logs": len(parsed),
        "errors": incident["error_count"],
        "incident_id": incident_id,
        "severity": incident["severity"],
        "root_cause": incident["root_cause"],
        "security_risk": incident["security_risk"],
        "ai_report": incident["ai_report"]
    }


@app.get("/incident/{id}")
def fetch_incident(id: int):
    return get_incident(id)
