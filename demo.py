"""
Demo and Testing Script
Tests all features of the Management System
"""

from database import create_tables, get_connection
from crud_enhanced import (
    add_student, add_employee, 
    view_students, view_employees,
    get_student_count, get_employee_count
)
from query_processor import QueryProcessor
from reports_enhanced import (
    department_wise_student_report,
    department_wise_employee_report,
    salary_statistics,
    combined_report
)

def demo():
    """Run a complete demo of the system"""
    
    print("\n" + "="*60)
    print("🚀 MANAGEMENT SYSTEM DEMO")
    print("="*60)
    
    # Step 1: Initialize database
    print("\n1️⃣  Initializing database...")
    create_tables()
    print("✅ Database ready")
    
    # Step 2: Add sample data
    print("\n2️⃣  Adding sample students...")
    sample_students = [
        ("Raj Kumar", "raj@example.com", "CSE", 3, "9876543210"),
        ("Priya Singh", "priya@example.com", "CSE", 2, "9876543211"),
        ("Amit Patel", "amit@example.com", "IT", 3, "9876543212"),
        ("Deepa Gupta", "deepa@example.com", "IT", 1, "9876543213"),
        ("Arun Nair", "arun@example.com", "ECE", 4, "9876543214"),
    ]
    
    for student in sample_students:
        try:
            add_student(*student)
        except:
            pass  # Skip if already exists
    
    print(f"✅ Added {len(sample_students)} students")
    
    # Step 3: Add sample employees
    print("\n3️⃣  Adding sample employees...")
    sample_employees = [
        ("Vikram Sharma", "vikram@example.com", "CSE", 120000, "2020-01-15"),
        ("Neha Verma", "neha@example.com", "IT", 110000, "2021-03-20"),
        ("Arjun Kulkarni", "arjun@example.com", "CSE", 130000, "2019-06-10"),
    ]
    
    for employee in sample_employees:
        try:
            add_employee(*employee)
        except:
            pass  # Skip if already exists
    
    print(f"✅ Added {len(sample_employees)} employees")
    
    # Step 4: Display all records
    print("\n4️⃣  Viewing all students...")
    students = view_students()
    print(f"Total students: {len(students)}")
    for s in students[:3]:  # Show first 3
        print(f"   {s[1]} ({s[3]})")
    
    print("\n5️⃣  Viewing all employees...")
    employees = view_employees()
    print(f"Total employees: {len(employees)}")
    for e in employees:
        print(f"   {e[1]} ({e[3]}) - ₹{e[4]}")
    
    # Step 5: Test AI Query Processor
    print("\n6️⃣  Testing AI Query Processor...")
    processor = QueryProcessor()
    
    test_queries = [
        "CSE department ke students dikhao",
        "Total students kitne hain?",
        "Highest salary wala employee",
        "3rd year students ki list",
        "Department-wise report"
    ]
    
    for query in test_queries:
        print(f"\n   📝 Query: {query}")
        result = processor.execute_query(query)
        if result['success']:
            if isinstance(result['data'], int):
                print(f"   ✅ Answer: {result['message']}")
            elif isinstance(result['data'], list) and result['data']:
                print(f"   ✅ Found {len(result['data'])} record(s)")
            else:
                print(f"   ✅ No data found")
        else:
            print(f"   ❌ {result['message']}")
    
    # Step 6: Generate reports
    print("\n7️⃣  Generating Reports...")
    
    print("\n   📊 Department-wise Student Report:")
    department_wise_student_report()
    
    print("   💰 Employee Salary Statistics:")
    salary_statistics()
    
    print("\n   📋 Combined System Report:")
    combined_report()
    
    print("\n" + "="*60)
    print("✅ DEMO COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\n🎯 Next Steps:")
    print("   1. Run 'python main.py' for the interactive menu")
    print("   2. Try different queries in the AI Assistant")
    print("   3. Export data to Excel using option 4")
    print("   4. Check README.md for detailed documentation")
    print("\n")

if __name__ == "__main__":
    demo()
