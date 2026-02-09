import os
import openai
import pandas as pd
from database import get_connection

# API key environment se
openai.api_key = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = """
You are an AI data analyst.
Convert user questions into SAFE SQL SELECT queries only.

Rules:
- Only SELECT queries allowed
- No DELETE, UPDATE, DROP, INSERT
- Table: students(id, name, email, department, year, phone)
Return ONLY SQL.
"""

def gpt_to_sql(question):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content.strip()

def run_ai_pipeline(question):
    sql = gpt_to_sql(question)

    if not sql.lower().startswith("select"):
        return "❌ Unsafe query blocked"

    conn = get_connection()
    df = pd.read_sql(sql, conn)
    conn.close()

    return df
