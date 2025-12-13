from database import get_connection

conn = get_connection()
cursor = conn.cursor()

query = "INSERT INTO attendance5 (emp_id, date, status) VALUES (%s, %s, %s)"
values = (1, "2025-12-12", "Present")

cursor.execute(query, values)
conn.commit()
print("Attendance saved!")
