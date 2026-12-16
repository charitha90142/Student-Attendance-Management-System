
import sqlite3
from datetime import date


def create_database():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_no TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll_no TEXT NOT NULL,
        date TEXT NOT NULL,
        status TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


def add_student():
    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO students (name, roll_no) VALUES (?, ?)",
            (name, roll_no)
        )
        conn.commit()
        print("Student Added Successfully!")

    except sqlite3.IntegrityError:
        print("Roll Number Already Exists!")

    conn.close()


def view_students():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n--- Student Details ---")

    for student in students:
        print("ID:", student[0])
        print("Name:", student[1])
        print("Roll Number:", student[2])
        print("-------------------")

    conn.close()


def mark_attendance():
    roll_no = input("Enter Roll Number: ")
    status = input("Enter P for Present or A for Absent: ").upper()

    if status not in ("P", "A"):
        print("Invalid Attendance Status!")
        return

    status = "Present" if status == "P" else "Absent"

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?", (roll_no,)
    )

    student = cursor.fetchone()

    if student:
        today = date.today().isoformat()

        cursor.execute("""
        INSERT INTO attendance (roll_no, date, status)
        VALUES (?, ?, ?)
        """, (roll_no, today, status))

        conn.commit()
        print("Attendance Marked Successfully!")
    else:
        print("Student Not Found!")

    conn.close()


def view_attendance():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT students.name, attendance.roll_no,
           attendance.date, attendance.status
    FROM attendance
    JOIN students
    ON students.roll_no = attendance.roll_no
    """)

    records = cursor.fetchall()

    print("\n--- Attendance Records ---")

    for record in records:
        print("Name:", record[0])
        print("Roll Number:", record[1])
        print("Date:", record[2])
        print("Status:", record[3])
        print("-------------------")

    conn.close()
def view_attendance():
    # Existing view attendance code
    conn.close()

def attendance_percentage():
    roll_no = input("Enter Roll Number: ")

    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*),
    SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END)
    FROM attendance
    WHERE roll_no = ?
    """, (roll_no,))

    total, present = cursor.fetchone()

    if total == 0:
        print("No Attendance Records Found!")
    else:
        percentage = (present / total) * 100
        print("Total Days:", total)
        print("Present Days:", present)
        print("Attendance Percentage:", percentage, "%")

    conn.close()


def main():
    create_database()

    while True:
        print("\n===== STUDENT ATTENDANCE SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Attendance")
        print("4. View Attendance")
        print("5. Attendance Percentage")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            view_attendance()
        elif choice == "5":
            attendance_percentage()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()


