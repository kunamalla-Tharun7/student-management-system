from fastapi import FastAPI,HTTPException
from schemas import StudentCreate,StudentUpdate
from crud import get_all_students,get_student_by_id,create_student,update_student,delete_student
app=FastAPI()

@app.get("/")
def home():
    return {
        "msg":"server running successfully"
    }

@app.get("/students")
def get_students():
    students=get_all_students()
    if students is not None:
        if len(students)>0:
            return students
        else:
            return {
                "msg":"no students found"
            }
@app.get("/students/{student_id}")
def get_student_byid(student_id:int):
    student=get_student_by_id(student_id)
    if student is not None:
        return student
    raise HTTPException(status_code=404,detail="student not found")

@app.post("/students/add_student")
def add_student(student:StudentCreate):
    create_student(
        student.name,
        student.age,
        student.email,
        student.branch
    )
    return {"msg":"student added succesfully"}

@app.put("/students/{student_id}")
def edit_student(student:StudentUpdate,student_id:int):
    existing_student=get_student_by_id(student_id)
    if existing_student:
        update_student(
            student.name,
            student.age,
            student.email,
            student.branch,
            student_id=student_id
        )
        return {"msg":"student got updated"}
    raise HTTPException(status_code=404,detail="student not found")

@app.delete("/students/delete_student")
def student_delete(student_id:int):
    existing_student=get_student_by_id(student_id)
    if existing_student is not None:
        delete_student(student_id)
        return {
            "msg":"student got deleted"
        }
    raise HTTPException(status_code=404,detail="Student not found")

