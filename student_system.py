import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# ---------------- DATA ----------------
students = []
FILE_NAME = "students.json"

# ---------------- FUNCTIONS ----------------

def calculate_grade(marks):
    percentage = sum(marks) / len(marks)

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


def add_student():
    sid = entry_id.get()
    name = entry_name.get()

    if not sid or not name:
        messagebox.showerror("Error", "ID and Name required!")
        return

    marks = []
    try:
        for sub in subjects:
            m = float(entries[sub].get())
            if m < 0 or m > 100:
                raise ValueError
            marks.append(m)
    except:
        messagebox.showerror("Error", "Marks must be between 0-100")
        return

    grade = calculate_grade(marks)

    student = {
        "id": sid,
        "name": name,
        "marks": marks,
        "total": sum(marks),
        "grade": grade
    }

    students.append(student)

    update_table()
    clear_fields()

    messagebox.showinfo("Success", f"Student Added! Grade: {grade}")


def update_table():
    for row in tree.get_children():
        tree.delete(row)

    for s in students:
        tree.insert("", "end", values=(s["id"], s["name"], s["total"], s["grade"]))


def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    for sub in subjects:
        entries[sub].delete(0, tk.END)


def save_data():
    with open(FILE_NAME, "w") as f:
        json.dump(students, f)

    messagebox.showinfo("Saved", "Records saved successfully!")


def load_data():
    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r") as f:
        data = json.load(f)
        students.clear()
        students.extend(data)

    update_table()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Student Result Management System")
root.geometry("700x600")

# Title
tk.Label(root, text="Student Result System", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

# ID
tk.Label(frame, text="Student ID").grid(row=0, column=0)
entry_id = tk.Entry(frame)
entry_id.grid(row=0, column=1)

# Name
tk.Label(frame, text="Name").grid(row=1, column=0)
entry_name = tk.Entry(frame)
entry_name.grid(row=1, column=1)

# Subjects
subjects = ["Math", "Science", "English", "ICT", "History"]
entries = {}

for i, sub in enumerate(subjects):
    tk.Label(frame, text=sub).grid(row=i+2, column=0)
    e = tk.Entry(frame)
    e.grid(row=i+2, column=1)
    entries[sub] = e

# Buttons
tk.Button(root, text="Add Student", command=add_student, width=20).pack(pady=5)
tk.Button(root, text="Save Records", command=save_data, width=20).pack(pady=5)
tk.Button(root, text="Load Records", command=load_data, width=20).pack(pady=5)
tk.Button(root, text="Clear Fields", command=clear_fields, width=20).pack(pady=5)
tk.Button(root, text="Exit", command=root.quit, width=20).pack(pady=5)

# Table
tree = ttk.Treeview(root, columns=("ID", "Name", "Total", "Grade"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Total", text="Total Marks")
tree.heading("Grade", text="Grade")
tree.pack(pady=10, fill="both", expand=True)

root.mainloop()
