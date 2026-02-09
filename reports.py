import pandas as pd
from database import get_connection

def export_students_to_excel():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    df.to_excel("students_report.xlsx", index=False)
    conn.close()
    print("✅ Data exported to students_report.xlsx")

def department_wise_report():
    conn = get_connection()
    df = pd.read_sql("SELECT department FROM students", conn)
    conn.close()
    report = df.value_counts()
    print("\n📊 Department-wise Student Count:")
    print(report)
