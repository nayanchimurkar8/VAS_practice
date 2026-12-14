from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mysql.connector

# Create FastAPI app
app = FastAPI()

# Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="nayan@2004",
        database="practicevac"
    )

# Student Model
class Student(BaseModel):
    name: str
    email: str

# Home API
@app.get("/")
def home():
    return {"message": "Welcome to Day 3 API"}

# Insert Student
@app.post("/insert")
def insert_student(student: Student):
    db = get_db_connection()
    cursor = db.cursor()
    query = "INSERT INTO students (name, email) VALUES (%s, %s)"
    values = (student.name, student.email)
    cursor.execute(query, values)
    db.commit()
    cursor.close()
    db.close()
    return {"message": "Student inserted successfully"}

# Get All Students
@app.get("/students")
def get_students():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return {"students": result}

# Update Student

# Update Student API
@app.put("/update/{student_id}")
def update_student(student_id: int, student: Student):
    db = get_db_connection()
    cursor = db.cursor()
    query = """
    UPDATE students
    SET name = %s, email = %s
    WHERE id = %s
    """
    values = (student.name, student.email, student_id)
    cursor.execute(query, values)
    db.commit()
    if cursor.rowcount == 0:
        cursor.close()
        db.close()
        return {"error": "Student not found"}
    cursor.close()
    db.close()

    return {"message": "Student updated successfully"}


# Delete Student
@app.delete("/delete/{student_id}")
def delete_student(student_id: int):
    db = get_db_connection()
    cursor = db.cursor()
    query = "DELETE FROM students WHERE id = %s"
    cursor.execute(query, (student_id,))
    db.commit()
    if cursor.rowcount == 0:
        cursor.close()
        db.close()
        raise HTTPException(status_code=404, detail="Student not found")
    cursor.close()
    db.close()
    return {"message": "Student deleted successfully"}
