import re

def parse_logs(raw_logs):
    parsed = []

    for line in raw_logs.split("\n"):
        if not line.strip():
            continue

        error = "ERROR" in line or "Exception" in line or "fail" in line
        ip = re.findall(r'\d+\.\d+\.\d+\.\d+', line)

        parsed.append({
            "raw": line,
            "is_error": error,
            "ip": ip[0] if ip else None
        })

    return parsed
