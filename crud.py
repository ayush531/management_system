from database import get_connection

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
