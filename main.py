
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# Student Class
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str


# Student Details
students = [
    Student(
        student_id=101,
        name="suraksha",
        department="IT",
        year=2,
        email="suraksha@gmail.com"
    ),
    Student(
        student_id=102,
        name="priya",
        department="CSE",
        year=3,
        email="priya@gmail.com"
    ),
    Student(
        student_id=103,
        name="sharmi",
        department="EEE",
        year=4,
        email="sharmi@gmail.com"
    )
]


# GET - Display All Students
@app.get("/Student")
def get_details():
    return students


# GET - Display Student by ID
@app.get("/Student/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student.student_id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# POST - Add New Student
@app.post("/Student")
def add_student(new_student: Student):

    for student in students:
        if student.student_id == new_student.student_id:
            raise HTTPException(
                status_code=409,
                detail="Student ID already exists"
            )

    students.append(new_student)

    return {
        "message": "Student added successfully",
        "student": new_student
    }


# PUT - Update Student Details
@app.put("/Student/{student_id}")
def update_student(student_id: int, updated_data: Student):

    for index, student in enumerate(students):

        if student.student_id == student_id:

            if updated_data.student_id != student_id:
                raise HTTPException(
                    status_code=400,
                    detail="Student ID cannot be changed"
                )

            students[index] = updated_data

            return {
                "message": "Student updated successfully",
                "student": updated_data
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# DELETE - Delete Student
@app.delete("/Student/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student.student_id == student_id:
            students.remove(student)

            return {
                "message": "Student deleted successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# TEST ALL OPERATIONS IN ONE API
@app.post("/Student/Test-All")
def test_all_operations():

    # GET Operation
    get_result = [s.model_dump() for s in students]

    # POST Operation
    new_student = Student(
        student_id=104,
        name="kavya",
        department="IT",
        year=2,
        email="kavya@gmail.com"
    )

    students.append(new_student)

    # PUT Operation
    updated_student = Student(
        student_id=102,
        name="Priya",
        department="IT",
        year=2,
        email="priya@gmail.com"
    )

    for index, student in enumerate(students):
        if student.student_id == 102:
            students[index] = updated_student

    # DELETE Operation
    deleted_student = None

    for student in students:
        if student.student_id == 103:
            deleted_student = student.model_dump()
            students.remove(student)
            break

    return {
        "GET": {
            "message": "Students displayed successfully",
            "students": get_result
        },

        "POST": {
            "message": "Student added successfully",
            "student": new_student
        },

        "PUT": {
            "message": "Student updated successfully",
            "student": updated_student
        },

        "DELETE": {
            "message": "Student deleted successfully",
            "student": deleted_student
        }
    }
