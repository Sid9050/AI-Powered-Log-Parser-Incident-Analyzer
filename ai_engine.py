import os
from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN")
)



def analyze(logs):
    errors = [l["raw"] for l in logs if l["is_error"]]

    if not errors:
        return {"status": "No errors detected"}

    joined = "\n".join(errors)

    prompt = f"""
You are a senior Site Reliability Engineer.

Analyze the following logs and return STRICT JSON in this exact format:

{{
  "root_cause": "string",
  "security_risk": true | false,
  "explanation": "string",
  "actions": ["step1", "step2", "step3"]
}}

Rules:
- Do NOT include markdown
- Do NOT include extra text
- Output ONLY valid JSON

Logs:
{joined}
"""

    try:
        completion = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=[
                {"role": "system", "content": "You are a production SRE AI."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=300
        )

        raw_text = completion.choices[0].message.content

        try:
            ai_json = json.loads(raw_text)
        except:
            ai_json = {
                "error": "AI returned invalid JSON",
                "raw_response": raw_text
            }

        return {
            "error_count": len(errors),
            "ai_report": ai_json
        }

    except Exception as e:
        return {
            "ai_error": str(e)
        }


def analyze(logs):
    errors = [l["raw"] for l in logs if l["is_error"]]

    if not errors:
        return {"error_count": 0, "ai_report": None}

    joined = "\n".join(errors)

    prompt = f"""
You are a senior Site Reliability Engineer.

Analyze the following logs and return STRICT JSON in this exact format:

{{
  "root_cause": "string",
  "security_risk": true | false,
  "explanation": "string",
  "actions": ["step1", "step2", "step3"]
}}

Rules:
- Do NOT include markdown
- Do NOT include extra text
- Output ONLY valid JSON

Logs:
{joined}
"""

    completion = client.chat.completions.create(
        model="meta-llama/Llama-3.1-8B-Instruct",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2,
        max_tokens=300
    )

    raw = completion.choices[0].message.content

    try:
        parsed = json.loads(raw)
    except:
        parsed = {"error": "Invalid JSON", "raw": raw}

    return {
        "error_count": len(errors),
        "ai_report": parsed
    }
