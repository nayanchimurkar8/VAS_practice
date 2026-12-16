from fastapi import FastAPI
from pydantic import BaseModel
from database import connection
import bcrypt

app = FastAPI()

class Student(BaseModel):
    name: str
    email: str
    password: str
    course: str


class Login(BaseModel):
    email: str
    password: str


@app.post("/register")
def register_student(student: Student):

    cursor = connection.cursor()
    # Hash the password -----
    hashed_password = bcrypt.hashpw(
        student.password.encode('utf-8'),
        bcrypt.gensalt() 
    )

    query = """
    INSERT INTO students (name, email, password, course)
    VALUES (%s, %s, %s, %s)
    """
    values = (
        student.name,
        student.email,
        hashed_password.decode('utf-8'),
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
    query = "SELECT * FROM students WHERE email = %s"
    cursor.execute(query, (student.email,))
    result = cursor.fetchone()
    cursor.close()
    if result:
        # Verify password
        if bcrypt.checkpw(
            student.password.encode('utf-8'),
            result[3].encode('utf-8')
        ):
            return {
                "message": "Login successful",
                "student_name": result[1]
            }
    return {
        "message": "Invalid email or password"
    }

# Display students API
@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary=True)
    query = "SELECT id, name, email, course FROM students"
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    return result
