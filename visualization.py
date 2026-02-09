import pandas as pd
import matplotlib.pyplot as plt
from database import get_connection

def load_students():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    conn.close()
    return df

# 1️⃣ Department-wise bar chart
def department_bar_chart():
    df = load_students()
    dept_count = df["department"].value_counts()

    dept_count.plot(kind="bar")
    plt.title("Department-wise Student Count")
    plt.xlabel("Department")
    plt.ylabel("Number of Students")
    plt.show()

# 2️⃣ Year-wise trend line chart
def year_trend_chart():
    df = load_students()
    year_count = df["year"].value_counts().sort_index()

    plt.plot(year_count.index, year_count.values, marker="o")
    plt.title("Year-wise Student Trend")
    plt.xlabel("Year")
    plt.ylabel("Number of Students")
    plt.show()

# 3️⃣ Department distribution pie chart
def department_pie_chart():
    df = load_students()
    dept_count = df["department"].value_counts()

    plt.pie(dept_count, labels=dept_count.index, autopct="%1.1f%%")
    plt.title("Student Distribution by Department")
    plt.show()
