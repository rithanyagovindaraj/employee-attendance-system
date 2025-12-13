from database import get_connection
from datetime import date

def add_employee():
    name = input("Enter employee name: ")
    role = input("Enter employee role: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO employees (name, role) VALUES (%s, %s)", (name, role))
    conn.commit()
    conn.close()

    print("Employee added successfully!\n")


def mark_attendance():
    emp_id = int(input("Enter employee ID: "))
    status = input("Enter status (Present/Absent): ")

    conn = get_connection()
    cursor = conn.cursor()

    today = date.today()

    cursor.execute("""
        INSERT INTO attendance (emp_id, date, status)
        VALUES (%s, %s, %s)
    """, (emp_id, today, status))

    conn.commit()
    conn.close()

    print("Attendance marked!\n")


def view_attendance():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employees.name, attendance.date, attendance.status
        FROM attendance
        JOIN employees ON employees.id = attendance.emp_id
    """)

    rows = cursor.fetchall()
    conn.close()

    print("\n--- Attendance Records ---")
    for row in rows:
        print(row)
    print()


def search_by_date():
    date_input = input("Enter date (YYYY-MM-DD): ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employees.name, attendance.status
        FROM attendance
        JOIN employees ON employees.id = attendance.emp_id
        WHERE attendance.date = %s
    """, (date_input,))

    rows = cursor.fetchall()
    conn.close()

    print("\n--- Attendance on", date_input, "---")
    for row in rows:
        print(row)
    print()


def menu():
    while True:
        print("""
===== Employee Attendance System =====
1. Add Employee
2. Mark Attendance
3. View All Attendance
4. Search Attendance by Date
5. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            search_by_date()
        elif choice == "5":
            break
        else:
            print("Invalid choice\n")

menu()
