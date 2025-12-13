import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",             # replace with your MySQL username
        password="your_password", # replace with your MySQL password
        database="attendance5_db"
    )
