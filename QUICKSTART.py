"""
QUICK START GUIDE
Get up and running in 5 minutes!
"""

# ============================================
# STEP 1: INSTALLATION
# ============================================

# Install required packages:
# pip install pandas openpyxl bcrypt

# ============================================
# STEP 2: INITIALIZE DATABASE
# ============================================

# Run once to create tables:
# python database.py

# ============================================
# STEP 3: RUN THE SYSTEM
# ============================================

# Option A: Interactive Menu (Recommended for beginners)
# python main.py

# Option B: Full Demo with Sample Data
# python demo.py

# ============================================
# STEP 4: TRY THE AI QUERY ASSISTANT
# ============================================

# When running main.py, select option 6
# Try these queries:

QUERIES_TO_TRY = [
    # English Queries
    "Show all CSE students",
    "How many students total?",
    "List 3rd year students",
    "Highest salary employee",
    "Department-wise report",
    
    # Hinglish Queries
    "CSE ke students dikhao",
    "Total students kitne hain?",
    "3rd year students ki list",
    "Highest salary wala employee kaun?",
    "Department-wise report banao"
]

# ============================================
# STEP 5: PYTHON CODE EXAMPLES
# ============================================

# Example 1: Add a Student
from crud_enhanced import add_student

add_student(
    name="Raj Kumar",
    email="raj@example.com",
    dept="CSE",
    year=3,
    phone="9876543210"
)

# Example 2: View All Students
from crud_enhanced import view_students

students = view_students()
for s in students:
    print(f"{s[1]} from {s[3]} (Year {s[4]})")

# Example 3: Use AI Query Processor
from query_processor import QueryProcessor

processor = QueryProcessor()
result = processor.execute_query("CSE students dikhao")
print(processor.format_results(result))

# Example 4: Generate Report
from reports_enhanced import department_wise_student_report

department_wise_student_report()

# Example 5: Search Students
from crud_enhanced import search_students

cse_students = search_students('department', 'CSE')

# ============================================
# MENU OPTIONS IN MAIN.PY
# ============================================

MENU_OPTIONS = {
    "1": "Add Student - Enter new student details",
    "2": "View Students - List all students",
    "3": "Delete Student - Remove by student ID",
    "4": "Export to Excel - Generate .xlsx file",
    "5": "Department Report - Statistics by dept",
    "6": "🤖 AI Query Assistant - Ask anything! ⭐",
    "7": "Exit - Quit the program"
}

# ============================================
# AI QUERY EXAMPLES WITH EXPECTED OUTPUTS
# ============================================

AI_EXAMPLES = {
    "CSE students": {
        "query": "CSE ke students dikhao",
        "output": "List of all CSE students with details"
    },
    
    "Total count": {
        "query": "Total students kitne hain?",
        "output": "Single number showing total students"
    },
    
    "Filter by year": {
        "query": "3rd year students ki list",
        "output": "All students in 3rd year"
    },
    
    "Salary": {
        "query": "Highest salary employee",
        "output": "Employee with maximum salary"
    },
    
    "Report": {
        "query": "Department-wise report",
        "output": "Count of students/employees per department"
    }
}

# ============================================
# TROUBLESHOOTING
# ============================================

TROUBLESHOOTING = {
    "Module not found": "Run: pip install pandas openpyxl bcrypt",
    "Database locked": "Close other instances and try again",
    "Email already exists": "Use unique email addresses",
    "Invalid query": "Check README.md for query format examples",
    "No results": "Try different search criteria"
}

# ============================================
# FILE STRUCTURE
# ============================================

FILES = {
    "main.py": "Interactive menu (START HERE)",
    "demo.py": "Full demo with sample data",
    "query_processor.py": "AI query engine",
    "crud_enhanced.py": "Enhanced CRUD operations",
    "reports_enhanced.py": "Advanced reporting",
    "database.py": "Database setup",
    "README.md": "Full documentation",
    "IMPLEMENTATION_SUMMARY.md": "What was built"
}

# ============================================
# NEXT STEPS
# ============================================

NEXT_STEPS = [
    "1. Run: python demo.py (see full system demo)",
    "2. Run: python main.py (interactive menu)",
    "3. Select option 6 in menu (AI Query Assistant)",
    "4. Try different queries from QUERIES_TO_TRY",
    "5. Read README.md for advanced features",
    "6. Explore crud_enhanced.py for more functions",
    "7. Check reports_enhanced.py for report generation"
]

# ============================================
# QUICK COMMAND REFERENCE
# ============================================

COMMANDS = """
Initialize:          python database.py
Run main menu:       python main.py
Run demo:           python demo.py
Test queries:       python query_processor.py
Install packages:   pip install pandas openpyxl bcrypt
"""

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 QUICK START GUIDE")
    print("="*60)
    
    print("\n📦 Installation:")
    print(COMMANDS)
    
    print("\n🎯 Next Steps:")
    for step in NEXT_STEPS:
        print(f"   {step}")
    
    print("\n💡 Try These Queries:")
    for q in QUERIES_TO_TRY[:5]:
        print(f"   • {q}")
    
    print("\n📚 Read these files:")
    print("   • README.md (Full documentation)")
    print("   • IMPLEMENTATION_SUMMARY.md (What was built)")
    
    print("\n" + "="*60)
    print("Ready? Start with: python main.py")
    print("="*60 + "\n")
