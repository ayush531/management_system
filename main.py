# ================== IMPORTS ==================
from database import create_tables
from crud import add_student, view_students, delete_student
from reports import export_students_to_excel, department_wise_report

from crud_enhanced import add_teacher, view_teachers, delete_teacher
from reports_enhanced import export_teachers_to_excel, department_wise_teacher_report

from query_processor import QueryProcessor
from ai_analytics import ai_analyst
from ml_model import train_model

from visualization import (
    department_bar_chart,
    year_trend_chart,
    department_pie_chart
)
from gpt_ai import gpt_query

q = input("Ask GPT AI: ")
print(gpt_query(q))

# ================== INIT ==================
create_tables()
processor = QueryProcessor()

# ================== MENU ==================
def display_menu():
    print("\n" + "=" * 60)
    print("📚 AI POWERED STUDENT / TEACHER MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1.  Add Student")
    print("2.  View Students")
    print("3.  Delete Student")
    print("4.  Export Students to Excel")
    print("5.  Student Department-wise Report")
    print("6.  🤖 AI Query Assistant (Natural Language)")
    print("7.  Add Teacher")
    print("8.  View Teachers")
    print("9.  Delete Teacher")
    print("10. Export Teachers to Excel")
    print("11. Teacher Department-wise Report")
    print("12. AI Data Analytics")
    print("13. Train ML Model")
    print("14. Department Bar Chart")
    print("15. Year Trend Chart")
    print("16. Department Pie Chart")
    print("17. Exit")
    print("=" * 60)

# ================== MAIN LOOP ==================
while True:
    display_menu()
    choice = input("\n👉 Enter choice: ").strip()

    # -------- STUDENT --------
    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        dept = input("Department: ")
        year = int(input("Year (1-4): "))
        phone = input("Phone: ")
        add_student(name, email, dept, year, phone)
        print("✅ Student added successfully!")

    elif choice == "2":
        students = view_students()
        if students:
            for s in students:
                print(f"ID:{s[0]} | Name:{s[1]} | Email:{s[2]} | Dept:{s[3]} | Year:{s[4]} | Phone:{s[5]}")
        else:
            print("❌ No students found")

    elif choice == "3":
        sid = int(input("Enter student ID: "))
        delete_student(sid)
        print("✅ Student deleted!")

    elif choice == "4":
        export_students_to_excel()

    elif choice == "5":
        department_wise_report()

    # -------- AI QUERY --------
    elif choice == "6":
        q = input("🤖 Ask AI (e.g. 'CSE ke students dikhao'): ")
        result = processor.execute_query(q)
        print(processor.format_results(result))

    # -------- TEACHER --------
    elif choice == "7":
        name = input("Name: ")
        email = input("Email: ")
        dept = input("Department: ")
        subject = input("Subject: ")
        phone = input("Phone: ")
        joining = input("Joining Date (YYYY-MM-DD): ") or None
        add_teacher(name, email, dept, subject, phone, joining)
        print("✅ Teacher added!")

    elif choice == "8":
        teachers = view_teachers()
        if teachers:
            for t in teachers:
                print(t)
        else:
            print("❌ No teachers found")

    elif choice == "9":
        tid = int(input("Enter teacher ID: "))
        delete_teacher(tid)
        print("✅ Teacher deleted!")

    elif choice == "10":
        export_teachers_to_excel()

    elif choice == "11":
        department_wise_teacher_report()

    # -------- AI + ML + DATA SCIENCE --------
    elif choice == "12":
        q = input("📊 Ask analytics question: ")
        ai_analyst(q)

    elif choice == "13":
        train_model()

    elif choice == "14":
        department_bar_chart()

    elif choice == "15":
        year_trend_chart()

    elif choice == "16":
        department_pie_chart()

    elif choice == "17":
        print("👋 Goodbye! Project Closed.")
        break

    else:
        print("❌ Invalid choice! Try again.")
