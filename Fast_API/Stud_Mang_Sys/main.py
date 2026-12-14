from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Q1. Create FastAPI application
app = FastAPI(title="Student Management System")

# Temporary storage (in-memory list)
students = []
next_id = 1


class StudentIn(BaseModel):
    name: str
    age: int
    course: str
    marks: float


@app.get("/")
def home():
    return {"message": "Student Management System is running"}


# Q2. Add Student
@app.post("/students")
def add_student(student: StudentIn):
    global next_id
    record = {"id": next_id, **student.model_dump()}
    students.append(record)
    next_id += 1
    return {"message": "Student added successfully"}


# Q3. Get All Students
@app.get("/students")
def get_students():
    return students


# Q4. Get Student By ID
@app.get("/students/{id}")
def get_student(id: int):
    for s in students:
        if s["id"] == id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")


# Q5. Update Student
@app.put("/students/{id}")
def update_student(id: int, updated: StudentIn):
    for s in students:
        if s["id"] == id:
            s.update(updated.model_dump())
            return {"message": "Student updated successfully"}
    raise HTTPException(status_code=404, detail="Student not found")


# Q6. Delete Student
@app.delete("/students/{id}")
def delete_student(id: int):
    for i, s in enumerate(students):
        if s["id"] == id:
            students.pop(i)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")