from fastapi import FastAPI
from pydantic import BaseModel
from database import connection

app = FastAPI()

class Student(BaseModel):
    name: str
    email: str
    password: str
    course: str

# Login model
class Login(BaseModel):
    email: str
    password: str

# Registration API
@app.post("/register")
def register_student(student: Student):
    cursor = connection.cursor()
    query = """
    INSERT INTO students (name, email, password, course)
    VALUES (%s, %s, %s, %s)
    """
    values = (
        student.name,
        student.email,
        student.password,
        student.course
    )
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {
        "message": "Registration successful"
    }

@app.post("/login")
def login_student(student: Login):
    cursor = connection.cursor()
    query = """
    SELECT * FROM students
    WHERE email = %s AND password = %s
    """
    values = (
        student.email,
        student.password
    )
    cursor.execute(query, values)
    result = cursor.fetchone()
    cursor.close()
    if result:
        return {
            "message": "Login successful",
            "student_name": result[1]
        }
    else:
        return {
            "message": "Invalid email or password"
        }

@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary=True)
    query = "SELECT * FROM students"
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    return result