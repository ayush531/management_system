# 📊 System Architecture & Data Flow Diagrams

## 1. SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                      │
│                      (main.py / gui.py)                      │
│  Menu: Add | View | Delete | Export | Report | Query | Exit │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              BUSINESS LOGIC LAYER                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Query Processor (query_processor.py) ⭐ AI Engine   │   │
│  │  - Parse natural language queries                   │   │
│  │  - Detect table & action                           │   │
│  │  - Extract filters (dept, year, salary)            │   │
│  │  - Build safe SQL with parameters                  │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  CRUD Operations (crud_enhanced.py)                 │   │
│  │  - Add/View/Update/Delete Students & Employees      │   │
│  │  - Search & Filter functions                        │   │
│  │  - Statistics (count, max, grouping)                │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Reporting (reports_enhanced.py)                    │   │
│  │  - Department-wise analysis                         │   │
│  │  - Excel export (time-stamped)                      │   │
│  │  - Salary statistics                                │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              DATA ACCESS LAYER                               │
│                  (database.py)                               │
│  - Connection management                                     │
│  - Query execution                                           │
│  - Parameter binding                                         │
│  - Error handling                                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              DATABASE LAYER                                  │
│                 (management.db)                              │
│                                                              │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐  │
│  │   STUDENTS     │  │   EMPLOYEES    │  │    ADMIN     │  │
│  │ ─────────────  │  │ ─────────────  │  │ ──────────── │  │
│  │ id (PK)        │  │ id (PK)        │  │ id (PK)      │  │
│  │ name           │  │ name           │  │ username     │  │
│  │ email (UNIQUE) │  │ email (UNIQUE) │  │ password     │  │
│  │ department     │  │ department     │  └──────────────┘  │
│  │ year           │  │ salary         │                    │
│  │ phone          │  │ joining_date   │                    │
│  └────────────────┘  └────────────────┘                    │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. QUERY PROCESSING FLOW

```
User Input (Natural Language)
│
│  "CSE ke students dikhao"
│
↓
┌─────────────────────────────────┐
│   STEP 1: PARSE QUERY            │
│   - Detect table type            │
│   - Identify language (EN/HI)    │
│   - Match keywords               │
└─────────────┬───────────────────┘
              │
              ↓ DETECTED: table="students", lang="hinglish"
              │
┌─────────────────────────────────┐
│   STEP 2: IDENTIFY ACTION        │
│   - SELECT (default)             │
│   - COUNT                        │
│   - MAX/MIN                      │
│   - REPORT                       │
└─────────────┬───────────────────┘
              │
              ↓ DETECTED: action="select"
              │
┌─────────────────────────────────┐
│   STEP 3: EXTRACT FILTERS        │
│   - Match department keywords    │
│   - Match year keywords          │
│   - Match salary ranges          │
└─────────────┬───────────────────┘
              │
              ↓ DETECTED: filters={"department": "CSE"}
              │
┌─────────────────────────────────┐
│   STEP 4: BUILD SQL              │
│   - Create base SELECT query     │
│   - Add WHERE clause             │
│   - Prepare parameters           │
└─────────────┬───────────────────┘
              │
              ↓ SQL: "SELECT * FROM students WHERE department = ?"
              │      params: ("CSE",)
              │
┌─────────────────────────────────┐
│   STEP 5: EXECUTE SAFELY         │
│   - Use parameterized binding    │
│   - Prevent SQL injection        │
│   - Handle errors                │
└─────────────┬───────────────────┘
              │
              ↓ RESULTS: [(1, 'Raj', 'raj@example.com', 'CSE', 3, '9876543210'),
              │           (2, 'Priya', 'priya@example.com', 'CSE', 2, '9876543211')]
              │
┌─────────────────────────────────┐
│   STEP 6: FORMAT OUTPUT          │
│   - Create human-readable table  │
│   - Add headers and borders      │
│   - Show metadata                │
└─────────────┬───────────────────┘
              │
              ↓
User Output (Formatted Results)
```

---

## 3. DATABASE SCHEMA DIAGRAM

```
STUDENTS TABLE
┌──────────────────────────────────────────┐
│ id (INT, PK, AUTOINCREMENT)              │
├──────────────────────────────────────────┤
│ name (TEXT)                              │
│ email (TEXT, UNIQUE) ────────────────┐  │
├──────────────────────────────────────┼──┤
│ department (TEXT)                    │  │
├──────────────────────────────────────┼──┤
│ year (INT) [1-4]                     │  │
├──────────────────────────────────────┼──┤
│ phone (TEXT)                         │  │
└──────────────────────────────────────┼──┘
                                       │
EMPLOYEES TABLE                        │
┌──────────────────────────────────────┼──┐
│ id (INT, PK, AUTOINCREMENT)          │  │
├──────────────────────────────────────┼──┤
│ name (TEXT)                          │  │
├──────────────────────────────────────┼──┤
│ email (TEXT, UNIQUE) ────────────────┘  │
├──────────────────────────────────────┐  │
│ department (TEXT)                    │  │
├──────────────────────────────────────┼──┤
│ salary (INT)                         │  │
├──────────────────────────────────────┼──┤
│ joining_date (TEXT)                  │  │
└──────────────────────────────────────┼──┘
                                       │
ADMIN TABLE                            │
┌──────────────────────────────────────┼──┐
│ id (INT, PK, AUTOINCREMENT)          │  │
├──────────────────────────────────────┼──┤
│ username (TEXT, UNIQUE)              │  │
├──────────────────────────────────────┼──┤
│ password (TEXT, BCRYPT HASHED) ──────┘  │
└──────────────────────────────────────────┘
```

---

## 4. APPLICATION FLOW DIAGRAM

```
START
  │
  ├─→ [Initialize Database]
  │   └─→ Create tables if not exist
  │
  ├─→ [Create QueryProcessor]
  │   └─→ Ready to parse queries
  │
  └─→ [Display Menu]
      │
      ├─ Choice 1: Add Student
      │ └─→ Input details → CRUD.add_student() → Database
      │
      ├─ Choice 2: View Students
      │ └─→ CRUD.view_students() → Display results
      │
      ├─ Choice 3: Delete Student
      │ └─→ Input ID → CRUD.delete_student() → Database
      │
      ├─ Choice 4: Export Excel
      │ └─→ Reports.export_to_excel() → students_report.xlsx
      │
      ├─ Choice 5: Department Report
      │ └─→ Reports.department_report() → Show statistics
      │
      ├─ Choice 6: AI Query Assistant ⭐ (MAIN FEATURE)
      │ │
      │ ├─→ Input: User natural language query
      │ │
      │ ├─→ QueryProcessor.parse_query()
      │ │   ├─ Detect table
      │ │   ├─ Identify action
      │ │   └─ Extract filters
      │ │
      │ ├─→ QueryProcessor.build_sql()
      │ │   └─ Create parameterized SQL
      │ │
      │ ├─→ QueryProcessor.execute_query()
      │ │   └─ Execute with Database
      │ │
      │ ├─→ QueryProcessor.format_results()
      │ │   └─ Format as readable table
      │ │
      │ └─→ Output: Formatted results
      │
      ├─ Choice 7: Exit
      │ └─→ BREAK
      │
      └─→ Loop until Exit chosen

END
```

---

## 5. SECURITY FLOW

```
USER INPUT
│
├─→ [Keyword Validation]
│   └─→ Check against allowed keywords
│       └─→ Department: CSE, IT, ECE, ME, Civil
│       └─→ Action: show, count, total, highest, report
│
├─→ [Intent Detection]
│   └─→ Parse safely without eval()
│
├─→ [Filter Extraction]
│   └─→ Match patterns with controlled values
│
├─→ [SQL Building]
│   └─→ Use parameterized queries ONLY
│       └─→ SQL: "SELECT * FROM students WHERE dept = ?"
│       └─→ Params: ("CSE",)
│
├─→ [Database Execution]
│   └─→ Send query + parameters separately
│   └─→ Database handles escaping
│   └─→ No string concatenation
│
└─→ [Result Formatting]
    └─→ Format for display

✅ SQL INJECTION: PREVENTED
✅ NO UNSAFE FUNCTIONS: eval(), exec()
✅ PARAMETERIZED: All user values bound separately
```

---

## 6. SUPPORTED QUERY PATTERNS

```
PATTERN 1: LIST QUERIES
┌──────────────────────────────────────┐
│ User Input: "CSE students dikhao"    │
│ Detection:                           │
│   - Table: students                  │
│   - Action: select                   │
│   - Filter: department = CSE         │
│ SQL: SELECT * FROM students          │
│      WHERE department = ?             │
│ Output: Table of CSE students        │
└──────────────────────────────────────┘

PATTERN 2: COUNT QUERIES
┌──────────────────────────────────────┐
│ User Input: "Total students kitne?"  │
│ Detection:                           │
│   - Table: students                  │
│   - Action: count                    │
│   - Filter: none                     │
│ SQL: SELECT COUNT(*) FROM students   │
│ Output: Single number (e.g., 45)     │
└──────────────────────────────────────┘

PATTERN 3: MAX/MIN QUERIES
┌──────────────────────────────────────┐
│ User Input: "Highest salary employee"│
│ Detection:                           │
│   - Table: employees                 │
│   - Action: max                      │
│   - Filter: none                     │
│ SQL: SELECT * FROM employees         │
│      ORDER BY salary DESC LIMIT 1    │
│ Output: Employee with highest salary │
└──────────────────────────────────────┘

PATTERN 4: FILTER QUERIES
┌──────────────────────────────────────┐
│ User Input: "3rd year students"      │
│ Detection:                           │
│   - Table: students                  │
│   - Action: select                   │
│   - Filter: year = 3                 │
│ SQL: SELECT * FROM students          │
│      WHERE year = ?                  │
│ Output: All 3rd year students        │
└──────────────────────────────────────┘

PATTERN 5: REPORT QUERIES
┌──────────────────────────────────────┐
│ User Input: "Department report"      │
│ Detection:                           │
│   - Table: students                  │
│   - Action: report                   │
│   - Filter: none                     │
│ SQL: SELECT department, COUNT(*)     │
│      FROM students GROUP BY dept     │
│ Output: Count per department         │
└──────────────────────────────────────┘
```

---

## 7. FILE DEPENDENCY DIAGRAM

```
main.py (Entry Point)
    ├── database.py (Core)
    │   └── Provides: get_connection(), create_tables()
    │
    ├── crud.py (Original CRUD)
    │   └── Provides: add_student(), view_students(), delete_student()
    │
    ├── reports.py (Original Reports)
    │   └── Provides: export_students_to_excel(), department_wise_report()
    │
    └── query_processor.py ⭐ (AI Engine)
        └── Provides: QueryProcessor class
            ├── parse_query()
            ├── extract_filters()
            ├── build_sql()
            ├── execute_query()
            └── format_results()

Enhanced Modules (Optional):
    
    crud_enhanced.py
        ├── Depends on: database.py
        └── Provides: Enhanced CRUD + search/statistics
    
    reports_enhanced.py
        ├── Depends on: database.py
        └── Provides: Advanced reports + employee data
    
    gui.py
        ├── Depends on: crud.py
        └── Provides: Tkinter interface

Testing:
    
    demo.py
        ├── Depends on: All modules
        └── Provides: Complete demo with sample data
```

---

## 8. PERFORMANCE CONSIDERATIONS

```
Operation          Complexity  Time
─────────────────  ──────────  ────────────
Add Student        O(1)        < 10ms
View All           O(n)        10-100ms (depends on size)
Search by Dept     O(n)        10-100ms
Count Total        O(1)        < 10ms (indexed)
Department Report  O(n)        10-100ms
Export to Excel    O(n)        100-500ms

Optimization Opportunities:
├─→ Add indexes on frequently searched columns
│   └─ INDEX on department, year, salary
├─→ Implement pagination for large datasets
├─→ Use connection pooling
├─→ Cache frequent queries
└─→ Migrate to PostgreSQL for scale
```

---

**These diagrams show the complete architecture of your system! 📊**
