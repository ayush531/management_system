import openai
import sqlite3
from database import get_connection
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = """
You are an AI that converts user questions into SAFE SQL SELECT queries.
Rules:
- Use only SELECT queries
- Never use DELETE, UPDATE, DROP
- Table: students(id, name, email, department, year, phone)
Return ONLY SQL, nothing else.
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

def execute_ai_query(question):
    sql = gpt_to_sql(question)

    # 🔐 Safety check
    if not sql.lower().startswith("select"):
        return "❌ Unsafe query blocked"

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    data = cur.fetchall()
    conn.close()

    return data
