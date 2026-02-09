import sqlite3
import bcrypt
from database import get_connection

def create_admin(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    cursor.execute(
        "INSERT INTO admin (username, password) VALUES (?, ?)",
        (username, hashed)
    )
    conn.commit()
    conn.close()

def login(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM admin WHERE username=?", (username,))
    row = cursor.fetchone()
    conn.close()

    if row and bcrypt.checkpw(password.encode(), row[0]):
        return True
    return False
