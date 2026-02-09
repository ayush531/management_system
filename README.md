# 📚 AI-Powered Student & Employee Management System

An intelligent backend management system built with Python, SQLite, and AI-powered natural language query processing.

## 🚀 Features

### Core Features
- ✅ **Student Management**: Add, view, update, delete students
- ✅ **Employee Management**: Full CRUD operations for employees
- ✅ **Database Management**: SQLite-based persistent storage
- ✅ **Excel Export**: Generate reports in Excel format
- 🤖 **AI Query Assistant**: Natural language query processing in English & Hinglish

### Smart Query Processing
The system understands natural language queries and converts them to SQL:

```
Examples of supported queries:

English:
- "Show all CSE students"
- "Total students count"
- "Highest salary employee"
- "3rd year students list"
- "Department-wise report"

Hinglish:
- "CSE department ke students dikhao"
- "Total students kitne hain?"
- "Salary zyada wala employee kaun hai?"
- "3rd year ke students ki list"
- "Department-wise report banao"
```

## 📁 Project Structure

```
management_system/
├── main.py                 # Main menu interface
├── database.py             # Database setup and connection
├── crud.py                 # Basic CRUD operations
├── crud_enhanced.py        # Enhanced CRUD + search functions
├── auth.py                 # Authentication (admin login)
├── reports.py              # Original reporting
├── reports_enhanced.py      # Enhanced reporting for employees
├── query_processor.py       # AI query processor (NLP to SQL)
├── gui.py                  # Tkinter GUI (optional)
└── management.db           # SQLite database file
```

## 🗄️ Database Schema

### Students Table
```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    department TEXT,
    year INTEGER,
    phone TEXT
)
```

### Employees Table
```sql
CREATE TABLE employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    department TEXT,
    salary INTEGER,
    joining_date TEXT
)
```

### Admin Table
```sql
CREATE TABLE admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
```

## 🎯 How to Use

### 1. Installation
```bash
pip install pandas openpyxl bcrypt
python database.py  # Create tables
```

### 2. Running the System
```bash
python main.py
```

### 3. Menu Options

```
📚 STUDENT MANAGEMENT SYSTEM
==================================================
1.  Add Student                  # Add new student
2.  View Students                # List all students
3.  Delete Student               # Remove student
4.  Export to Excel              # Generate Excel report
5.  Department-wise Report       # Statistics by department
6.  🤖 AI Query Assistant        # Ask anything!
7.  Exit                         # Quit program
==================================================
```

## 🤖 AI Query Assistant Examples

### Query Type: List Students
```
Input:  "CSE department ke students dikhao"
Output: Shows all CSE department students with details
```

### Query Type: Count
```
Input:  "Total students kitne hain?"
Output: Total students: 45
```

### Query Type: Highest/Lowest
```
Input:  "Highest salary wala employee kaun hai?"
Output: Shows employee with maximum salary
```

### Query Type: Filter by Year
```
Input:  "3rd year students ki list"
Output: Shows all 3rd year students
```

### Query Type: Department Report
```
Input:  "Department-wise report banao"
Output: Shows count of students/employees per department
```

## 💻 Code Examples

### Using CRUD Functions
```python
from crud_enhanced import add_student, view_students, search_students

# Add student
add_student("Raj Kumar", "raj@example.com", "CSE", 3, "9876543210")

# View all students
students = view_students()

# Search by department
cse_students = search_students('department', 'CSE')
```

### Using Query Processor
```python
from query_processor import QueryProcessor

processor = QueryProcessor()

# Execute any natural language query
result = processor.execute_query("CSE department ke students dikhao")
formatted = processor.format_results(result)
print(formatted)
```

### Using Reports
```python
from reports_enhanced import (
    export_students_to_excel,
    department_wise_student_report,
    salary_statistics
)

# Generate reports
export_students_to_excel()
department_wise_student_report()
salary_statistics()
```

## 🔒 Security Features

- ✅ **SQL Injection Prevention**: Parameterized queries
- ✅ **Password Security**: Bcrypt hashing for admin credentials
- ✅ **Safe Execution**: No raw SQL execution with user input
- ✅ **Unique Constraints**: Email uniqueness enforced

## 🎨 Features Breakdown

### 1. Query Processor (query_processor.py)
- Parses natural language queries (English & Hinglish)
- Detects table (students/employees)
- Identifies action (select, count, max, min, report)
- Extracts filters (department, year, salary)
- Builds safe parameterized SQL
- Formats results in human-readable tables

### 2. Enhanced CRUD (crud_enhanced.py)
- Search operations
- Update operations with selective field update
- Statistics functions (get_highest_salary_employee, etc.)
- Support for both students and employees

### 3. Enhanced Reports (reports_enhanced.py)
- Time-stamped Excel exports
- Multiple report types
- Department-wise analysis
- Year-wise analysis (for students)
- Salary statistics (for employees)
- Combined system reports

## 🧪 Testing

Test the AI query processor:
```bash
python query_processor.py
```

This will run example queries and show formatted results.

## 📊 Sample Output

```
==================================================
📊 Department-wise Student Report
==================================================
Department | Count
-----------+-------
CSE        |   15
IT         |   12
ECE        |   10
ME         |    8
Civil      |    6
==================================================
```

## 🚀 Advanced Features

### Natural Language Understanding
- ✅ Understands English and Hinglish
- ✅ Flexible query formats
- ✅ Keyword-based parsing
- ✅ Department abbreviation recognition (CSE, IT, ECE, ME, Civil)

### Intelligent Filtering
- ✅ Department filtering
- ✅ Year filtering (1st, 2nd, 3rd, 4th)
- ✅ Salary range queries
- ✅ Date-based filtering

### Smart Actions
- ✅ SELECT queries
- ✅ COUNT aggregations
- ✅ MAX/MIN operations
- ✅ GROUP BY reports

## 🔧 Future Enhancements

1. Add user authentication system
2. Implement more complex NLP patterns
3. Add data visualization (charts/graphs)
4. Multi-language support
5. REST API interface
6. Web dashboard with Flask/Django

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Created as a comprehensive management system for educational institutions and organizations.

---

**Happy Managing! 🎉**
