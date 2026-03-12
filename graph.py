import sqlite3
import matplotlib.pyplot as plt

def show_graph():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name,average FROM students")
    data = cursor.fetchall()

    names = [i[0] for i in data]
    averages = [i[1] for i in data]

    plt.bar(names, averages)

    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.show()