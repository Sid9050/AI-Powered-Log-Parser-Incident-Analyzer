import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(os.getenv("DATABASE_URL"))
conn.autocommit = True

def insert_incident(data):
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO incidents 
        (fingerprint, error_count, severity, root_cause, security_risk, ai_report)
        VALUES (%s,%s,%s,%s,%s,%s)
        ON CONFLICT (fingerprint) DO NOTHING
        RETURNING id
    """, (
        data["fingerprint"],
        data["error_count"],
        data["severity"],
        data["root_cause"],
        data["security_risk"],
        data["ai_report"]
    ))
    row = cur.fetchone()
    return row[0] if row else None

def get_incident(id):
    cur = conn.cursor()
    cur.execute("SELECT * FROM incidents WHERE id=%s", (id,))
    return cur.fetchone()
