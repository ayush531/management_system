import tkinter as tk
from tkinter import ttk, messagebox
from collections import Counter
from crud_enhanced import (
    add_student, view_students, delete_student,
    add_teacher, view_teachers, delete_teacher
)
from reports_enhanced import (
    export_students_to_excel, department_wise_student_report,
    export_teachers_to_excel, department_wise_teacher_report
)
try:
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    _HAS_MATPLOTLIB = True
except Exception:
    _HAS_MATPLOTLIB = False


class StudentGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Student Management System")
        self.geometry("800x520")
        self.resizable(False, False)

        style = ttk.Style(self)
        style.theme_use('clam')

        header = ttk.Frame(self, padding=(10, 10))
        header.pack(fill='x')
        # use a tk.Label so we can easily change foreground for a pulsing effect
        self.header_label = tk.Label(header, text="Student Management", font=(None, 16, 'bold'))
        self.header_label.pack(side='left')

        main = ttk.Frame(self, padding=(10, 5))
        main.pack(fill='both', expand=True)

        # Notebook for Students / Teachers
        notebook = ttk.Notebook(main)
        notebook.place(x=10, y=10, width=770, height=460)

        # Student Tab
        student_tab = ttk.Frame(notebook)
        notebook.add(student_tab, text='Students')

        # Teacher Tab
        teacher_tab = ttk.Frame(notebook)
        notebook.add(teacher_tab, text='Teachers')

        # Left: Form (Students)
        form = ttk.LabelFrame(student_tab, text='Add Student', padding=(12, 12))
        form.place(x=10, y=10, width=300, height=220)

        ttk.Label(form, text='Name').grid(row=0, column=0, sticky='w')
        self.name_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.name_var, width=30).grid(row=0, column=1, pady=4)

        ttk.Label(form, text='Email').grid(row=1, column=0, sticky='w')
        self.email_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.email_var, width=30).grid(row=1, column=1, pady=4)

        ttk.Label(form, text='Department').grid(row=2, column=0, sticky='w')
        self.dept_var = tk.StringVar()
        ttk.Combobox(form, textvariable=self.dept_var, values=['CSE','IT','ECE','ME','Civil'], state='readonly', width=28).grid(row=2, column=1, pady=4)

        ttk.Label(form, text='Year').grid(row=3, column=0, sticky='w')
        self.year_var = tk.StringVar()
        ttk.Spinbox(form, from_=1, to=4, textvariable=self.year_var, width=28).grid(row=3, column=1, pady=4)

        ttk.Label(form, text='Phone').grid(row=4, column=0, sticky='w')
        self.phone_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.phone_var, width=30).grid(row=4, column=1, pady=4)

        ttk.Button(form, text='Add Student', command=self.add_student).grid(row=5, column=0, columnspan=2, pady=(8,0), sticky='ew')

        # Right: Table (reduced height to make space for an embedded chart)
        table_frame = ttk.LabelFrame(student_tab, text='Students', padding=(8, 8))
        table_frame.place(x=320, y=10, width=440, height=260)

        columns = ('id','name','email','department','year','phone')
        self.tree = ttk.Treeview(table_frame, columns=columns, show='headings', selectmode='browse')
        for col in columns:
            self.tree.heading(col, text=col.title())
            width = 60 if col=='id' else 120
            self.tree.column(col, width=width, anchor='center')

        vsb = ttk.Scrollbar(table_frame, orient='vertical', command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient='horizontal', command=self.tree.xview)
        self.tree.configure(yscroll=vsb.set, xscroll=hsb.set)
        self.tree.place(x=0, y=0, width=420, height=220)
        vsb.place(x=420, y=0, height=220)
        hsb.place(x=0, y=220, width=420)

        # Embedded chart area for students (below the table)
        chart_frame = ttk.LabelFrame(student_tab, text='Students Chart', padding=(8, 8))
        chart_frame.place(x=320, y=280, width=440, height=140)
        self.student_chart_frame = chart_frame
        if not _HAS_MATPLOTLIB:
            ttk.Label(chart_frame, text='Install matplotlib to see embedded charts').pack(expand=True)
        else:
            # create a small Figure and canvas for embedding
            self.student_fig = Figure(figsize=(4.2, 1.4), dpi=100)
            self.student_canvas = FigureCanvasTkAgg(self.student_fig, master=chart_frame)
            self.student_canvas.get_tk_widget().pack(fill='both', expand=True)

        # Bottom actions
        actions = ttk.Frame(student_tab)
        actions.place(x=10, y=240, width=300, height=120)

        ttk.Button(actions, text='Refresh', command=self.refresh_table).grid(row=0, column=0, padx=6, pady=6)
        ttk.Button(actions, text='Delete Selected', command=self.delete_selected).grid(row=0, column=1, padx=6, pady=6)
        ttk.Button(actions, text='Export to Excel', command=self.export_excel).grid(row=1, column=0, padx=6, pady=6)
        ttk.Button(actions, text='Department Report', command=self.department_report).grid(row=1, column=1, padx=6, pady=6)
        ttk.Button(actions, text='Show Chart', command=self.show_student_chart).grid(row=2, column=0, padx=6, pady=6)

        self.status = ttk.Label(self, text='Ready', relief='sunken', anchor='w')
        self.status.pack(side='bottom', fill='x')

        # Small indeterminate progress bar used during exports
        self.progress = ttk.Progressbar(self, mode='indeterminate')

        # Start header pulsing animation
        self._pulse_header()

        # initial load
        self.refresh_table()

        # ---------------- TEACHERS TAB UI ----------------
        # Left: Form (Teachers)
        tform = ttk.LabelFrame(teacher_tab, text='Add Teacher', padding=(12, 12))
        tform.place(x=10, y=10, width=300, height=260)

        ttk.Label(tform, text='Name').grid(row=0, column=0, sticky='w')
        self.tname_var = tk.StringVar()
        ttk.Entry(tform, textvariable=self.tname_var, width=30).grid(row=0, column=1, pady=4)

        ttk.Label(tform, text='Email').grid(row=1, column=0, sticky='w')
        self.temail_var = tk.StringVar()
        ttk.Entry(tform, textvariable=self.temail_var, width=30).grid(row=1, column=1, pady=4)

        ttk.Label(tform, text='Department').grid(row=2, column=0, sticky='w')
        self.tdept_var = tk.StringVar()
        ttk.Combobox(tform, textvariable=self.tdept_var, values=['CSE','IT','ECE','ME','Civil'], state='readonly', width=28).grid(row=2, column=1, pady=4)

        ttk.Label(tform, text='Subject').grid(row=3, column=0, sticky='w')
        self.tsubject_var = tk.StringVar()
        ttk.Entry(tform, textvariable=self.tsubject_var, width=30).grid(row=3, column=1, pady=4)

        ttk.Label(tform, text='Phone').grid(row=4, column=0, sticky='w')
        self.tphone_var = tk.StringVar()
        ttk.Entry(tform, textvariable=self.tphone_var, width=30).grid(row=4, column=1, pady=4)

        ttk.Label(tform, text='Joining Date').grid(row=5, column=0, sticky='w')
        self.tjoining_var = tk.StringVar()
        ttk.Entry(tform, textvariable=self.tjoining_var, width=30).grid(row=5, column=1, pady=4)

        ttk.Button(tform, text='Add Teacher', command=self.add_teacher).grid(row=6, column=0, columnspan=2, pady=(8,0), sticky='ew')

        # Right: Teacher Table
        ttable_frame = ttk.LabelFrame(teacher_tab, text='Teachers', padding=(8, 8))
        ttable_frame.place(x=320, y=10, width=440, height=410)

        tcolumns = ('id','name','email','department','subject','phone','joining_date')
        self.ttree = ttk.Treeview(ttable_frame, columns=tcolumns, show='headings', selectmode='browse')
        for col in tcolumns:
            self.ttree.heading(col, text=col.title())
            width = 50 if col=='id' else 110
            self.ttree.column(col, width=width, anchor='center')

        tvsb = ttk.Scrollbar(ttable_frame, orient='vertical', command=self.ttree.yview)
        thsb = ttk.Scrollbar(ttable_frame, orient='horizontal', command=self.ttree.xview)
        self.ttree.configure(yscroll=tvsb.set, xscroll=thsb.set)
        self.ttree.place(x=0, y=0, width=400, height=340)
        tvsb.place(x=400, y=0, height=340)
        thsb.place(x=0, y=340, width=400)

        # Teacher actions
        tactions = ttk.Frame(teacher_tab)
        tactions.place(x=10, y=280, width=300, height=120)
        ttk.Button(tactions, text='Refresh', command=self.refresh_teachers).grid(row=0, column=0, padx=6, pady=6)
        ttk.Button(tactions, text='Delete Selected', command=self.delete_selected_teacher).grid(row=0, column=1, padx=6, pady=6)
        ttk.Button(tactions, text='Export to Excel', command=self.export_teachers).grid(row=1, column=0, padx=6, pady=6)
        ttk.Button(tactions, text='Dept Report', command=self.department_teacher_report).grid(row=1, column=1, padx=6, pady=6)
        ttk.Button(tactions, text='Show Chart', command=self.show_teacher_chart).grid(row=2, column=0, padx=6, pady=6)

        # Load teachers
        self.refresh_teachers()

    def set_status(self, msg):
        self.status.config(text=msg)

    def add_student(self):
        name = self.name_var.get().strip()
        email = self.email_var.get().strip()
        dept = self.dept_var.get().strip()
        year = self.year_var.get().strip()
        phone = self.phone_var.get().strip()

        if not (name and email and dept and year):
            messagebox.showwarning('Missing fields', 'Please fill Name, Email, Department and Year')
            return

        try:
            add_student(name, email, dept, int(year), phone)
            self.set_status('✅ Student added')
            self.clear_form()
            self.refresh_table()
            # flash the last row added
            children = self.tree.get_children()
            if children:
                self._flash_row(self.tree, children[-1])
        except Exception as e:
            messagebox.showerror('Error', f'Could not add student: {e}')

    # ---------------- TEACHER ACTIONS ----------------
    def add_teacher(self):
        name = self.tname_var.get().strip()
        email = self.temail_var.get().strip()
        dept = self.tdept_var.get().strip()
        subject = self.tsubject_var.get().strip()
        phone = self.tphone_var.get().strip()
        joining = self.tjoining_var.get().strip() or None

        if not (name and email and dept and subject):
            messagebox.showwarning('Missing fields', 'Please fill Name, Email, Department and Subject')
            return

        try:
            add_teacher(name, email, dept, subject, phone, joining)
            self.set_status('✅ Teacher added')
            self.clear_teacher_form()
            self.refresh_teachers()
            # flash the last teacher row added
            tchildren = self.ttree.get_children()
            if tchildren:
                self._flash_row(self.ttree, tchildren[-1])
        except Exception as e:
            messagebox.showerror('Error', f'Could not add teacher: {e}')

    def refresh_teachers(self):
        for r in getattr(self, 'ttree').get_children():
            self.ttree.delete(r)
        try:
            rows = view_teachers()
            for r in rows:
                self.ttree.insert('', 'end', values=r)
            self.set_status(f'Loaded {len(rows)} teachers')
        except Exception as e:
            self.set_status(f'Error loading teachers: {e}')

    def delete_selected_teacher(self):
        sel = self.ttree.selection()
        if not sel:
            messagebox.showinfo('Select', 'Please select a teacher to delete')
            return
        item = self.ttree.item(sel)
        tid = item['values'][0]
        if messagebox.askyesno('Confirm', f'Delete teacher ID {tid}?'):
            try:
                delete_teacher(tid)
                self.set_status('✅ Teacher deleted')
                self.refresh_teachers()
            except Exception as e:
                messagebox.showerror('Error', f'Could not delete: {e}')

    def export_teachers(self):
        try:
            # show progress while exporting
            self.progress.pack(side='bottom', fill='x')
            self.progress.start(10)
            self.update_idletasks()
            filename = export_teachers_to_excel()
            self.progress.stop()
            self.progress.pack_forget()
            messagebox.showinfo('Exported', f'Exported to {filename}')
            self.set_status(f'Exported to {filename}')
        except Exception as e:
            messagebox.showerror('Error', f'Export failed: {e}')

    def department_teacher_report(self):
        try:
            df = department_wise_teacher_report()
            messagebox.showinfo('Report', 'Teacher department-wise report printed to console')
            self.set_status('Teacher department-wise report generated')
        except Exception as e:
            messagebox.showerror('Error', f'Report failed: {e}')

    def clear_teacher_form(self):
        self.tname_var.set('')
        self.temail_var.set('')
        self.tdept_var.set('')
        self.tsubject_var.set('')
        self.tphone_var.set('')
        self.tjoining_var.set('')

    def refresh_table(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        try:
            rows = view_students()
            for r in rows:
                self.tree.insert('', 'end', values=r)
            self.set_status(f'Loaded {len(rows)} students')
        except Exception as e:
            self.set_status(f'Error loading students: {e}')

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo('Select', 'Please select a student to delete')
            return
        item = self.tree.item(sel)
        sid = item['values'][0]
        if messagebox.askyesno('Confirm', f'Delete student ID {sid}?'):
            try:
                delete_student(sid)
                self.set_status('✅ Student deleted')
                self.refresh_table()
            except Exception as e:
                messagebox.showerror('Error', f'Could not delete: {e}')

    def export_excel(self):
        try:
            # show progress while exporting
            self.progress.pack(side='bottom', fill='x')
            self.progress.start(10)
            self.update_idletasks()
            filename = export_students_to_excel()
            self.progress.stop()
            self.progress.pack_forget()
            messagebox.showinfo('Exported', f'Exported to {filename}')
            self.set_status(f'Exported to {filename}')
        except Exception as e:
            messagebox.showerror('Error', f'Export failed: {e}')

    def department_report(self):
        try:
            df = department_wise_student_report()
            # department_wise_student_report already prints to console; show a simple dialog
            messagebox.showinfo('Report', 'Department-wise report printed to console')
            self.set_status('Department-wise report generated')
        except Exception as e:
            messagebox.showerror('Error', f'Report failed: {e}')

    def clear_form(self):
        self.name_var.set('')
        self.email_var.set('')
        self.dept_var.set('')
        self.year_var.set('1')
        self.phone_var.set('')

    # ---------- Simple animations ----------
    def _pulse_header(self):
        # change header label foreground between two colors
        try:
            cur = getattr(self, '_pulse_state', 0)
            colors = ('#123456', '#0066cc')
            self.header_label.config(fg=colors[cur])
            self._pulse_state = 1 - cur
            # repeat every 700ms
            self.after(700, self._pulse_header)
        except Exception:
            pass

    def _flash_row(self, tree, item, duration=600):
        # briefly change background of a single row by applying a tag
        tag = '_flash'
        try:
            tree.tag_configure(tag, background='yellow')
            # add tag to item
            prev_tags = tree.item(item).get('tags', ())
            tree.item(item, tags=prev_tags + (tag,))

            def _clear():
                # remove our tag while preserving other tags
                cur = tuple(t for t in tree.item(item).get('tags', ()) if t != tag)
                tree.item(item, tags=cur)

            self.after(duration, _clear)
        except Exception:
            pass

    def _plot_counts(self, parent, counts, title='Counts'):
        if not _HAS_MATPLOTLIB:
            messagebox.showerror('Missing dependency', 'Install matplotlib to show charts: pip install matplotlib')
            return

        labels = list(counts.keys())
        values = [counts[k] for k in labels]

        win = tk.Toplevel(self)
        win.title(title)
        win.geometry('640x420')

        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        bars = ax.bar(labels, values, color='#4c72b0')
        ax.set_title(title)
        ax.set_ylabel('Count')
        ax.set_xlabel('Category')

        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.1, f'{int(h)}', ha='center', va='bottom')

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

    def show_student_chart(self):
        try:
            rows = view_students()
            if not rows:
                messagebox.showinfo('No data', 'No students available to plot')
                return
            # department is at index 3 in student rows
            depts = [r[3] for r in rows if r and len(r) > 3]
            counts = Counter(depts)
            self._plot_counts(self, counts, title='Students by Department')
        except Exception as e:
            messagebox.showerror('Error', f'Could not build chart: {e}')

    def show_teacher_chart(self):
        try:
            rows = view_teachers()
            if not rows:
                messagebox.showinfo('No data', 'No teachers available to plot')
                return
            # department is at index 3 in teacher rows
            depts = [r[3] for r in rows if r and len(r) > 3]
            counts = Counter(depts)
            self._plot_counts(self, counts, title='Teachers by Department')
        except Exception as e:
            messagebox.showerror('Error', f'Could not build chart: {e}')


if __name__ == '__main__':
    app = StudentGUI()
    app.mainloop()
