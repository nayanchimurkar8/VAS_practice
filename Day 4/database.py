import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nayan@2004",
    database="student_db"
)

print("Database connected successfully")