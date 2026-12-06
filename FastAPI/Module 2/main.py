from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

def load_data():
    with open("students.json", "r") as f:
        data = json.load(f)
    return data

################################

@app.get("/")
def hello():
    return "Student Management System API"

@app.get("/about")  # get holo read korar request 
def about():
    return "A fully functional API to manage our student records"

@app.get("/view")
def students_view():
    data = load_data()
    return data

@app.get("/view/{student_id}")
def view_student_by_id(student_id: str = Path(..., description = "Student id of the student", example = "S001")):
    data = load_data()
    if student_id in data:
        return data[student_id] # eta ekta python dictionary tay data -> vhitor key diyechi
    else:
        # return "Student not found"
        raise HTTPException(status_code = 404, detail = "Student not found")