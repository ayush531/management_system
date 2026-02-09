"""
Enhanced CRUD operations for Students and Employees
"""

from database import get_connection

# ==================== STUDENTS ====================

def add_student(name, email, dept, year, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name,email,department,year,phone) VALUES (?,?,?,?,?)",
        (name, email, dept, year, phone)
    )
    conn.commit()
    conn.close()

def view_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_student(sid):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()
    conn.close()

def update_student(sid, name=None, email=None, dept=None, year=None, phone=None):
    """Update student information"""
    conn = get_connection()
    cursor = conn.cursor()
    
    updates = []
    params = []
    
    if name:
        updates.append("name = ?")
        params.append(name)
    if email:
        updates.append("email = ?")
        params.append(email)
    if dept:
        updates.append("department = ?")
        params.append(dept)
    if year:
        updates.append("year = ?")
        params.append(year)
    if phone:
        updates.append("phone = ?")
        params.append(phone)
    
    if updates:
        params.append(sid)
        sql = f"UPDATE students SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(sql, params)
        conn.commit()
    
    conn.close()

def search_students(column, value):
    """Search students by any column"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM students WHERE {column} = ?", (value,))
    data = cursor.fetchall()
    conn.close()
    return data

# ==================== EMPLOYEES ====================

def add_employee(name, email, dept, salary, joining_date):
    """Add a new employee"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO employees (name, email, department, salary, joining_date) VALUES (?, ?, ?, ?, ?)",
        (name, email, dept, salary, joining_date)
    )
    conn.commit()
    conn.close()

def view_employees():
    """Get all employees"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_employee(emp_id):
    """Delete an employee"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
    conn.commit()
    conn.close()

def update_employee(emp_id, name=None, email=None, dept=None, salary=None, joining_date=None):
    """Update employee information"""
    conn = get_connection()
    cursor = conn.cursor()
    
    updates = []
    params = []
    
    if name:
        updates.append("name = ?")
        params.append(name)
    if email:
        updates.append("email = ?")
        params.append(email)
    if dept:
        updates.append("department = ?")
        params.append(dept)
    if salary:
        updates.append("salary = ?")
        params.append(salary)
    if joining_date:
        updates.append("joining_date = ?")
        params.append(joining_date)
    
    if updates:
        params.append(emp_id)
        sql = f"UPDATE employees SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(sql, params)
        conn.commit()
    
    conn.close()

def search_employees(column, value):
    """Search employees by any column"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM employees WHERE {column} = ?", (value,))
    data = cursor.fetchall()
    conn.close()
    return data

# ==================== STATISTICS ====================

def get_student_count():
    """Get total student count"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_employee_count():
    """Get total employee count"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM employees")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_students_by_department(dept):
    """Get all students in a department"""
    return search_students('department', dept)

def get_employees_by_department(dept):
    """Get all employees in a department"""
    return search_employees('department', dept)

def get_highest_salary_employee():
    """Get employee with highest salary"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees ORDER BY salary DESC LIMIT 1")
    data = cursor.fetchone()
    conn.close()
    return data

def get_employees_by_year(year):
    """Get employees who joined in a specific year"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees WHERE substr(joining_date, 1, 4) = ?", (str(year),))
    data = cursor.fetchall()
    conn.close()
    return data

# ==================== TEACHERS ====================

def add_teacher(name, email, dept, subject, phone, joining_date=None):
    """Add a new teacher"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO teachers (name, email, department, subject, phone, joining_date) VALUES (?, ?, ?, ?, ?, ?)",
        (name, email, dept, subject, phone, joining_date)
    )
    conn.commit()
    conn.close()

def view_teachers():
    """Get all teachers"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teachers")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_teacher(tid):
    """Delete a teacher"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM teachers WHERE id=?", (tid,))
    conn.commit()
    conn.close()

def search_teachers(column, value):
    """Search teachers by any column"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM teachers WHERE {column} = ?", (value,))
    data = cursor.fetchall()
    conn.close()
    return data

def get_teacher_count():
    """Get total teacher count"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM teachers")
    count = cursor.fetchone()[0]
    conn.close()
    return count
