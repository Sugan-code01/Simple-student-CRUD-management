import sqlite3
import os
from tabulate import tabulate

DB_FILE = "students.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()
print(f"Connected to SQLite database: {DB_FILE}")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT,
    email TEXT UNIQUE
)
""")
conn.commit()

class StudentCRUD:

    @staticmethod
    def create_student():
        name = input("Enter Name: ").strip()
        age = input("Enter Age: ").strip()
        grade = input("Enter Grade: ").strip().upper()
        email = input("Enter Email: ").strip()

        cursor.execute(
            "INSERT INTO students (name, age, grade, email) VALUES (?, ?, ?, ?)",
            (name, age, grade, email)
        )
        conn.commit()
        print("Student added successfully!")

    @staticmethod
    def read_students():
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        if not rows:
            print("No students found.")
            return
        print(tabulate(rows, headers=["ID", "Name", "Age", "Grade", "Email"], tablefmt="grid"))

    @staticmethod
    def update_student():
        sid = input("Enter Student ID to update: ").strip()
        cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
        data = cursor.fetchone()

        if not data:
            print("Student not found!")
            return

        new_name = input(f"Update Name ({data[1]}): ").strip() or data[1]
        new_age = input(f"Update Age ({data[2]}): ").strip() or data[2]
        new_grade = input(f"Update Grade ({data[3]}): ").strip() or data[3]
        new_email = input(f"Update Email ({data[4]}): ").strip() or data[4]

        cursor.execute(
            "UPDATE students SET name=?, age=?, grade=?, email=? WHERE id=?",
            (new_name, new_age, new_grade, new_email, sid)
        )
        conn.commit()
        print("Student updated successfully!")

    @staticmethod
    def delete_student():
        sid = input("Enter Student ID to delete: ").strip()
        cursor.execute("DELETE FROM students WHERE id=?", (sid,))
        conn.commit()
        print("Student deleted successfully!")

    @staticmethod
    def search_student():
        name = input("Enter name to search: ").strip().lower()
        cursor.execute("SELECT * FROM students WHERE LOWER(name) LIKE ?", ('%' + name + '%',))
        rows = cursor.fetchall()
        if not rows:
            print("No student found!")
            return
        print(tabulate(rows, headers=["ID", "Name", "Age", "Grade", "Email"], tablefmt="grid"))

def menu():
    while True:
        print("==============================")
        print("    STUDENT MANAGEMENT SYSTEM ")
        print("==============================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            StudentCRUD.create_student()
        elif choice == "2":
            StudentCRUD.read_students()
        elif choice == "3":
            StudentCRUD.update_student()
        elif choice == "4":
            StudentCRUD.delete_student()
        elif choice == "5":
            StudentCRUD.search_student()
        elif choice == "6":
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()
    cursor.close()
    conn.close()
