import pandas as pd
import numpy as np
from database import get_connection

# 1️⃣ Load data from SQL
def load_students():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    conn.close()
    return df

# 2️⃣ Data Cleaning
def clean_data(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

# 3️⃣ Descriptive Analytics
def basic_stats():
    df = clean_data(load_students())
    print("\n📊 BASIC STATISTICS")
    print(df.describe(include="all"))

# 4️⃣ Department-wise Analysis
def department_analysis():
    df = clean_data(load_students())
    result = df.groupby("department").count()["id"]
    print("\n🏫 Department-wise Student Count")
    print(result)

# 5️⃣ Year-wise Trend
def year_trend():
    df = clean_data(load_students())
    trend = df.groupby("year").count()["id"]
    print("\n📈 Year-wise Student Trend")
    print(trend)

# 6️⃣ Top Departments
def top_departments():
    df = clean_data(load_students())
    top = df["department"].value_counts().head(3)
    print("\n🔥 Top 3 Departments")
    print(top)
