"""
Enhanced reporting and data analysis module
Supports students and employees
"""

import pandas as pd
from database import get_connection
from datetime import datetime

def export_students_to_excel():
    """Export all students to Excel"""
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    conn.close()
    
    filename = f"students_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    print(f"✅ Students exported to {filename}")
    return filename

def export_employees_to_excel():
    """Export all employees to Excel"""
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM employees", conn)
    conn.close()
    
    filename = f"employees_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    print(f"✅ Employees exported to {filename}")
    return filename

def department_wise_student_report():
    """Generate department-wise student distribution report"""
    conn = get_connection()
    df = pd.read_sql("SELECT department, COUNT(*) as count FROM students GROUP BY department", conn)
    conn.close()
    
    print("\n" + "="*50)
    print("📊 DEPARTMENT-WISE STUDENT REPORT")
    print("="*50)
    print(df.to_string(index=False))
    print("="*50 + "\n")
    
    return df

def department_wise_employee_report():
    """Generate department-wise employee distribution report"""
    conn = get_connection()
    df = pd.read_sql("SELECT department, COUNT(*) as count FROM employees GROUP BY department", conn)
    conn.close()
    
    print("\n" + "="*50)
    print("📊 DEPARTMENT-WISE EMPLOYEE REPORT")
    print("="*50)
    print(df.to_string(index=False))
    print("="*50 + "\n")
    
    return df

def year_wise_student_report():
    """Generate year-wise student distribution report"""
    conn = get_connection()
    df = pd.read_sql("SELECT year, COUNT(*) as count FROM students GROUP BY year ORDER BY year", conn)
    conn.close()
    
    print("\n" + "="*50)
    print("📚 YEAR-WISE STUDENT REPORT")
    print("="*50)
    for _, row in df.iterrows():
        print(f"Year {int(row['year'])}: {int(row['count'])} students")
    print("="*50 + "\n")
    
    return df

def salary_statistics():
    """Generate salary statistics for employees"""
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM employees", conn)
    conn.close()
    
    if len(df) == 0:
        print("❌ No employees found")
        return None
    
    print("\n" + "="*50)
    print("💰 SALARY STATISTICS")
    print("="*50)
    print(f"Total Employees: {len(df)}")
    print(f"Average Salary: ₹{df['salary'].mean():,.2f}")
    print(f"Highest Salary: ₹{df['salary'].max():,.2f}")
    print(f"Lowest Salary: ₹{df['salary'].min():,.2f}")
    print(f"Median Salary: ₹{df['salary'].median():,.2f}")
    print("="*50 + "\n")
    
    return {
        'total': len(df),
        'average': df['salary'].mean(),
        'max': df['salary'].max(),
        'min': df['salary'].min(),
        'median': df['salary'].median()
    }

def combined_report():
    """Generate a combined report for both students and employees"""
    conn = get_connection()
    
    student_count = pd.read_sql("SELECT COUNT(*) as count FROM students", conn).iloc[0, 0]
    employee_count = pd.read_sql("SELECT COUNT(*) as count FROM employees", conn).iloc[0, 0]
    
    student_depts = pd.read_sql("SELECT COUNT(DISTINCT department) as count FROM students", conn).iloc[0, 0]
    employee_depts = pd.read_sql("SELECT COUNT(DISTINCT department) as count FROM employees", conn).iloc[0, 0]
    
    conn.close()
    
    print("\n" + "="*50)
    print("📋 SYSTEM SUMMARY REPORT")
    print("="*50)
    print(f"Total Students: {student_count}")
    print(f"Total Employees: {employee_count}")
    print(f"Student Departments: {student_depts}")
    print(f"Employee Departments: {employee_depts}")
    print(f"Total Records: {student_count + employee_count}")
    print("="*50 + "\n")

# Alias for backward compatibility
def department_wise_report():
    """Original function - now calls student report"""
    return department_wise_student_report()

def export_teachers_to_excel():
    """Export all teachers to Excel"""
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM teachers", conn)
    conn.close()

    filename = f"teachers_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    print(f"✅ Teachers exported to {filename}")
    return filename

def department_wise_teacher_report():
    """Generate department-wise teacher distribution report"""
    conn = get_connection()
    df = pd.read_sql("SELECT department, COUNT(*) as count FROM teachers GROUP BY department", conn)
    conn.close()

    print("\n" + "="*50)
    print("📊 DEPARTMENT-WISE TEACHER REPORT")
    print("="*50)
    print(df.to_string(index=False))
    print("="*50 + "\n")

    return df
