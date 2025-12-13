from database import get_connection

conn = get_connection()
cursor = conn.cursor()

query = "INSERT INTO employees (name, role) VALUES (%s, %s)"
values = ("Rithanya", "Developer")

cursor.execute(query, values)
conn.commit()

print("Inserted!")
