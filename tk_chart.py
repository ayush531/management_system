import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pandas as pd
from database import get_connection

root = tk.Tk()
root.title("Tkinter Analytics Chart")

conn = get_connection()
df = pd.read_sql("SELECT department FROM students", conn)
conn.close()

fig, ax = plt.subplots()
df["department"].value_counts().plot(kind="bar", ax=ax)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.draw()
canvas.get_tk_widget().pack()

root.mainloop()
