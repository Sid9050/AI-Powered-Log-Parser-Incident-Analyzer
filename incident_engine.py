import hashlib
import json
from ai_engine import analyze

def fingerprint(logs):
    combined = "".join([l["raw"] for l in logs])
    return hashlib.md5(combined.encode()).hexdigest()

def calculate_severity(error_count, security):
    if security:
        return "P0"
    if error_count > 20:
        return "P1"
    if error_count > 5:
        return "P2"
    return "P3"

def process(logs):
    fp = fingerprint(logs)
    ai = analyze(logs)

    if ai["error_count"] == 0:
        return None

    report = ai["ai_report"]
    severity = calculate_severity(ai["error_count"], report.get("security_risk", False))

    return {
        "fingerprint": fp,
        "error_count": ai["error_count"],
        "severity": severity,
        "root_cause": report.get("root_cause"),
        "security_risk": report.get("security_risk"),
        "ai_report": json.dumps(report)
    }
