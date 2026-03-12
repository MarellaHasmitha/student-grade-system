import tkinter as tk
from tkinter import ttk, filedialog
import sqlite3
import csv

from database import create_db
from grade_logic import calculate_result
from graph import show_graph
from tkinter import messagebox

create_db()

root = tk.Tk()
root.title("Student Grade Management System")
root.geometry("900x600")

# ------------------ TOP BAR ------------------

top_frame = tk.Frame(root)
top_frame.pack(fill="x", pady=10)

title = tk.Label(top_frame, text="Student Grade Management System",
                 font=("Arial",18,"bold"))
title.pack(side="left", padx=10)


# ------------------ SEARCH FRAME ------------------

search_frame = tk.Frame(root)

search_label = tk.Label(search_frame,text="Enter Roll No")
search_label.pack(side="left", padx=5)

search_entry = tk.Entry(search_frame)
search_entry.pack(side="left", padx=5)


def search_student():

    roll = search_entry.get().strip()

    if roll == "":
        result_label.config(text="Please enter Roll Number")
        return

    table.pack(pady=20)

    for row in table.get_children():
        table.delete(row)

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, roll, name, average, grade FROM students WHERE roll=?",
        (roll,)
    )

    data = cursor.fetchall()

    if data:
        for row in data:
            table.insert("", tk.END, text=row[0], values=row[1:])
        result_label.config(text="Student Found")
    else:
        result_label.config(text="No student found")

    conn.close()


def show_search():
    search_frame.pack(pady=10)

search_btn2 = tk.Button(search_frame,text="Search",command=search_student)
search_btn2.pack(side="left", padx=5)


# ------------------ TOPPER FUNCTION ------------------

def show_topper():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT name, roll, average FROM students
    ORDER BY average DESC LIMIT 1
    """)

    data = cursor.fetchone()

    if data:
        result_label.config(
            text=f"Topper: {data[0]} | Roll: {data[1]} | Average: {data[2]:.2f}"
        )
    else:
        result_label.config(text="No students in database")

    conn.close()


# ------------------ MENU BUTTONS ------------------

search_btn = tk.Button(top_frame,text="Search",command=show_search)
search_btn.pack(side="right", padx=5)

topper_btn = tk.Button(top_frame,text="Topper",command=show_topper)
topper_btn.pack(side="right", padx=5)

graph_btn = tk.Button(top_frame,text="Graph",command=show_graph)
graph_btn.pack(side="right", padx=5)


# ------------------ INPUT FRAME ------------------

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame,text="Name").grid(row=0,column=0)
name_entry = tk.Entry(frame)
name_entry.grid(row=0,column=1)

tk.Label(frame,text="Roll").grid(row=0,column=2)
roll_entry = tk.Entry(frame)
roll_entry.grid(row=0,column=3)

tk.Label(frame,text="Math").grid(row=1,column=0)
math_entry = tk.Entry(frame)
math_entry.grid(row=1,column=1)

tk.Label(frame,text="Science").grid(row=1,column=2)
science_entry = tk.Entry(frame)
science_entry.grid(row=1,column=3)

tk.Label(frame,text="English").grid(row=2,column=0)
english_entry = tk.Entry(frame)
english_entry.grid(row=2,column=1)

tk.Label(frame,text="Computer").grid(row=2,column=2)
computer_entry = tk.Entry(frame)
computer_entry.grid(row=2,column=3)

tk.Label(frame,text="Social").grid(row=3,column=0)
social_entry = tk.Entry(frame)
social_entry.grid(row=3,column=1)


# ------------------ RESULT DISPLAY ------------------

result_label = tk.Label(root,text="",font=("Arial",12))
result_label.pack(pady=10)


# ------------------ CALCULATE RESULT ------------------
def calculate():

    # Check if any field is empty
    if (
        name_entry.get()=="" or
        roll_entry.get()=="" or
        math_entry.get()=="" or
        science_entry.get()=="" or
        english_entry.get()=="" or
        computer_entry.get()=="" or
        social_entry.get()==""
    ):
        result_label.config(text="All fields must be filled before calculating result!")
        return

    try:
        marks = [
            int(math_entry.get()),
            int(science_entry.get()),
            int(english_entry.get()),
            int(computer_entry.get()),
            int(social_entry.get())
        ]
    except ValueError:
        result_label.config(text="Marks must be numbers!")
        return

    total,avg,grade,result = calculate_result(marks)

    result_label.config(
        text=f"Total: {total}   Average: {avg:.2f}   Grade: {grade}   Result: {result}"
    )

calc_btn = tk.Button(root,text="Calculate Result",command=calculate)
calc_btn.pack()


# ------------------ SAVE STUDENT ------------------

def save_student():

    name = name_entry.get()
    roll = roll_entry.get()

    if name == "" or roll == "":
        result_label.config(text="Name and Roll Number are required")
        return

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    # CHECK DUPLICATE ROLL NUMBER
    cursor.execute("SELECT * FROM students WHERE roll=?", (roll,))
    existing = cursor.fetchone()

    if existing:
        result_label.config(text="Student already exists with this Roll Number. Duplicates not allowed!")
        conn.close()
        return

    marks = [
        int(math_entry.get()),
        int(science_entry.get()),
        int(english_entry.get()),
        int(computer_entry.get()),
        int(social_entry.get())
    ]

    total,avg,grade,result = calculate_result(marks)

    cursor.execute("""
    INSERT INTO students
    (name,roll,math,science,english,computer,social,total,average,grade,result)
    VALUES (?,?,?,?,?,?,?,?,?,?,?)
    """,(name,roll,*marks,total,avg,grade,result))

    conn.commit()
    conn.close()

    result_label.config(text="Student saved successfully!")
    
save_btn = tk.Button(root,text="Save Student",command=save_student)
save_btn.pack(pady=5)


# ------------------ TABLE ------------------

table = ttk.Treeview(root)

table["columns"] = ("Roll","Name","Average","Grade")

table.column("#0",width=50)
table.column("Roll",width=100)
table.column("Name",width=150)
table.column("Average",width=100)
table.column("Grade",width=100)

table.heading("#0",text="ID")
table.heading("Roll",text="Roll")
table.heading("Name",text="Name")
table.heading("Average",text="Average")
table.heading("Grade",text="Grade")


# ------------------ LOAD STUDENTS ------------------

def load_students():

    for row in table.get_children():
        table.delete(row)

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id,roll,name,average,grade FROM students")

    for row in cursor.fetchall():
        table.insert("",tk.END,text=row[0],values=row[1:])

    conn.close()


# ------------------ SHOW STUDENTS BUTTON ------------------

def show_students():
    table.pack(pady=20)
    load_students()

show_students_btn = tk.Button(root,text="Show Students List",command=show_students)
show_students_btn.pack(pady=10)

def delete_student():

    selected = table.selection()

    if not selected:
        result_label.config(text="Please select a student to delete")
        return

    confirm = messagebox.askyesno("Confirm Delete","Are you sure you want to delete this student?")

    if not confirm:
        return

    selected_item = selected[0]
    student_id = table.item(selected_item)["text"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))

    conn.commit()
    conn.close()

    result_label.config(text="Student deleted successfully")

    load_students()


delete_btn = tk.Button(root,text="Delete Selected Student",command=delete_student)
delete_btn.pack(pady=5)
# ------------------ DOWNLOAD LIST ------------------

def download_list():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    file = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV File","*.csv")]
    )

    if file:

        with open(file,"w",newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
            "ID","Name","Roll","Math","Science","English",
            "Computer","Social","Total","Average","Grade","Result"
            ])

            writer.writerows(data)

    conn.close()

download_btn = tk.Button(root,text="Download Student List",command=download_list)
download_btn.pack()


# ------------------ RUN APP ------------------

root.mainloop()