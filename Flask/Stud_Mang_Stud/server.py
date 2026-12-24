# ============================================================
# 🎓 FastAPI Student Management System (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy pymysql
# Run: uvicorn server:app --reload
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# ------------------------------------------------------------
# 🚀 App
# ------------------------------------------------------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------------------------------------
# 🗄️ MySQL Configuration
# ------------------------------------------------------------
DATABASE_URL = "mysql+pymysql://root:Akhil%40123@Localhost:3306/student_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ------------------------------------------------------------
# 🧱 Table Model
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    course = Column(String(100))
    marks = Column(Integer)

# Create table
Base.metadata.create_all(bind=engine)

# ------------------------------------------------------------
# 🧾 Schema (Pydantic)
# ------------------------------------------------------------
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    marks: int

    model_config = ConfigDict(from_attributes=True)

# ------------------------------------------------------------
# 🔌 DB Dependency
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def find_student(student_id: int, db: Session):
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# ------------------------------------------------------------
# 🏠 Home
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}

# ------------------------------------------------------------
# ✅ CREATE
# ------------------------------------------------------------
@app.post("/students")
def create_student(student: Student, db: Session = Depends(get_db)):
    if db.query(StudentDB).filter(StudentDB.id == student.id).first():
        raise HTTPException(status_code=400, detail="ID already exists")

    new_student = StudentDB(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {"message": "Student added successfully", "data": Student.model_validate(new_student)}

# ------------------------------------------------------------
# ✅ READ ALL
# ------------------------------------------------------------
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).all()
    return {"count": len(students), "data": [Student.model_validate(s) for s in students]}

# ------------------------------------------------------------
# ✅ READ ONE
# ------------------------------------------------------------
@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    return Student.model_validate(find_student(student_id, db))

# ------------------------------------------------------------
# ✅ UPDATE
# ------------------------------------------------------------
@app.put("/students/{student_id}")
def update_student(student_id: int, updated: Student, db: Session = Depends(get_db)):
    student = find_student(student_id, db)

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course
    student.marks = updated.marks

    db.commit()
    db.refresh(student)

    return {"message": "Updated successfully", "data": Student.model_validate(student)}

# ------------------------------------------------------------
# ✅ DELETE
# ------------------------------------------------------------
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = find_student(student_id, db)
    db.delete(student)
    db.commit()

    return {"message": "Deleted successfully"}
