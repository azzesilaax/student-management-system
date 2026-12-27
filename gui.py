
import tkinter as tk
from tkinter import ttk, messagebox

from student_management.models import Student


class StudentGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("750x550")
        self.root.configure(bg="#F1F5F9")

        self.students = {}

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Student Management System",
            font=("Arial", 22, "bold"),
            bg="#24364B",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        form = tk.Frame(self.root, bg="#F1F5F9")
        form.pack(pady=20)

        self.entries = {}

        fields = ["Student ID", "Name", "Email"]

        for i, field in enumerate(fields):
            tk.Label(
                form,
                text=field,
                font=("Arial", 11),
                bg="#F1F5F9"
            ).grid(row=i, column=0, padx=10, pady=8, sticky="w")

            entry = tk.Entry(form, width=35, font=("Arial", 11))
            entry.grid(row=i, column=1, padx=10, pady=8)

            self.entries[field] = entry

        buttons = tk.Frame(self.root, bg="#F1F5F9")
        buttons.pack(pady=10)

        tk.Button(
            buttons, text="Add Student",
            command=self.add_student,
            bg="#2563EB", fg="white", width=16
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            buttons, text="Update Student",
            command=self.update_student,
            bg="#16A34A", fg="white", width=16
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            buttons, text="Delete Student",
            command=self.delete_student,
            bg="#DC2626", fg="white", width=16
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            buttons, text="Clear Fields",
            command=self.clear_fields,
            bg="#64748B", fg="white", width=16
        ).grid(row=0, column=3, padx=5)

        tk.Label(
            self.root,
            text="Student List",
            font=("Arial", 15, "bold"),
            bg="#F1F5F9"
        ).pack(pady=10)

        self.tree = ttk.Treeview(
            self.root,
            columns=("ID", "Name", "Email"),
            show="headings",
            height=10
        )

        self.tree.heading("ID", text="Student ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Email", text="Email")

        self.tree.column("ID", width=120)
        self.tree.column("Name", width=200)
        self.tree.column("Email", width=300)

        self.tree.pack(padx=20, fill="both", expand=True)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    def add_student(self):

        try:
            student_id = int(self.entries["Student ID"].get())
            name = self.entries["Name"].get().strip()
            email = self.entries["Email"].get().strip()

            if not name or not email or student_id <= 0:
                raise ValueError("Please enter valid student information.")

            if student_id in self.students:
                raise ValueError("Student ID already exists.")

            student = Student(student_id, name, email)

            self.students[student_id] = student

            self.tree.insert(
                "", "end",
                values=(student_id, name, email)
            )

            messagebox.showinfo("Success", "Student added successfully!")
            self.clear_fields()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def select_student(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        self.clear_fields()

        self.entries["Student ID"].insert(0, values[0])
        self.entries["Name"].insert(0, values[1])
        self.entries["Email"].insert(0, values[2])

        self.entries["Student ID"].config(state="readonly")

    def update_student(self):

        try:
            student_id = int(self.entries["Student ID"].get())

            if student_id not in self.students:
                raise ValueError("Please select an existing student.")

            name = self.entries["Name"].get().strip()
            email = self.entries["Email"].get().strip()

            if not name or not email:
                raise ValueError("Name and email cannot be empty.")

            student = self.students[student_id]
            student.name = name
            student.email = email

            selected = self.tree.selection()

            if selected:
                self.tree.item(
                    selected[0],
                    values=(student_id, name, email)
                )

            messagebox.showinfo("Success", "Student updated successfully!")
            self.clear_fields()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def delete_student(self):

        try:
            student_id = int(self.entries["Student ID"].get())

            if student_id not in self.students:
                raise ValueError("Please select an existing student.")

            confirm = messagebox.askyesno(
                "Confirm",
                "Are you sure you want to delete this student?"
            )

            if not confirm:
                return

            del self.students[student_id]

            for item in self.tree.selection():
                self.tree.delete(item)

            messagebox.showinfo("Success", "Student deleted successfully!")
            self.clear_fields()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def clear_fields(self):

        self.entries["Student ID"].config(state="normal")

        for entry in self.entries.values():
            entry.delete(0, tk.END)


if __name__ == "__main__":

    root = tk.Tk()
    app = StudentGUI(root)
    root.mainloop()
