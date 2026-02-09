import tkinter as tk
from tkinter import messagebox

from crud import add_student, view_students
from visualization import (
    department_bar_chart,
    year_trend_chart,
    department_pie_chart
)
from ai_analytics import ai_analyst

# ---------- FUNCTIONS ----------
def add_student_gui():
    try:
        add_student(
            name_entry.get(),
            email_entry.get(),
            dept_entry.get(),
            int(year_entry.get()),
            phone_entry.get()
        )
        messagebox.showinfo("Success", "Student Added Successfully")
        clear_entries()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def view_students_gui():
    win = tk.Toplevel(root)
    win.title("All Students")
    data = view_students()
    for s in data:
        tk.Label(win, text=str(s)).pack()

def clear_entries():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

def ai_query_gui():
    query = ai_entry.get()
    ai_analyst(query)

# ---------- GUI ----------
root = tk.Tk()
root.title("AI Powered Student Analytics Dashboard")
root.geometry("600x650")

tk.Label(root, text="AI STUDENT MANAGEMENT DASHBOARD",
         font=("Arial", 16, "bold")).pack(pady=10)

# ---------- FORM ----------
tk.Label(root, text="Add Student").pack()

name_entry = tk.Entry(root, width=40)
email_entry = tk.Entry(root, width=40)
dept_entry = tk.Entry(root, width=40)
year_entry = tk.Entry(root, width=40)
phone_entry = tk.Entry(root, width=40)

tk.Label(root, text="Name").pack(); name_entry.pack()
tk.Label(root, text="Email").pack(); email_entry.pack()
tk.Label(root, text="Department").pack(); dept_entry.pack()
tk.Label(root, text="Year").pack(); year_entry.pack()
tk.Label(root, text="Phone").pack(); phone_entry.pack()

tk.Button(root, text="Add Student", command=add_student_gui,
          bg="green", fg="white").pack(pady=5)

tk.Button(root, text="View Students", command=view_students_gui).pack(pady=5)

# ---------- CHARTS ----------
tk.Label(root, text="Data Visualization").pack(pady=10)

tk.Button(root, text="Department Bar Chart",
          command=department_bar_chart).pack()
tk.Button(root, text="Year Trend Chart",
          command=year_trend_chart).pack()
tk.Button(root, text="Department Pie Chart",
          command=department_pie_chart).pack()

# ---------- AI ----------
tk.Label(root, text="AI Analytics Query").pack(pady=10)
ai_entry = tk.Entry(root, width=50)
ai_entry.pack()
tk.Button(root, text="Ask AI", command=ai_query_gui,
          bg="blue", fg="white").pack(pady=5)

root.mainloop()
