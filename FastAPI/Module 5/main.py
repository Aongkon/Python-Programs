from fastapi import FastAPI, Path, HTTPException, Query, Body
from pydantic import BaseModel, Field
from typing import Annotated, Optional
import json
from fastapi.responses import JSONResponse

app = FastAPI()

# pydantic data validation
class Student(BaseModel):
    id: Annotated[str, Field(..., description = "Student id of the student", example = 'S001')]
    name: Annotated[str, Field(..., description = "Student name")]
    age: Annotated[int, Field(..., gt = 0, lt = 100, description = "Age of the student", example = '12')]
    student_class: Annotated[int, Field(..., gt = 0, lt = 13)]
    roll: Annotated[int, Field(..., gt = 0, lt = 101)]
    Math: Annotated[int, Field(..., gt = 0, lt = 101)]
    English: Annotated[int, Field(..., gt = 0, lt = 101)]
    Science: Annotated[int, Field(..., gt = 0, lt = 101)]
    phone: Annotated[str, Field(..., example = "01700000000")] 

class StudentUpdate(BaseModel):
    # id: Annotated[Optional[str], Field(default=None)] # ekhane id thakbe na karon id ta thakbe amader path e 
    name: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[str], Field(default=None)]
    student_class: Annotated[Optional[str], Field(default=None)]
    roll: Annotated[Optional[str], Field(default=None)]
    Math: Annotated[Optional[str], Field(default=None)]
    English: Annotated[Optional[str], Field(default=None)]
    Science: Annotated[Optional[str], Field(default=None)]
    phone: Annotated[Optional[str], Field(default=None)]


##############

def load_data():
    with open("students.json", "r") as f:
        data = json.load(f)
    return data

def save_data(data):
    with open("students.json", "w") as f:
        json.dump(data, f)

################################

@app.get("/")
def hello():
    return "Student Management System API"

@app.get("/about") 
def about():
    return "A fully functional API to manage our student records"

@app.get("/view")
def students_view():
    data = load_data()
    return data
##########

# path parameter
@app.get("/view/{student_id}")
def view_student_by_id(student_id: str = Path(..., description = "Student id of the student", example = "S001")):
    data = load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code = 404, detail = "Student not found")

# sorting
@app.get("/sort")
def view_sorted_student(sorted_by: str = Query(..., description = "Sort on the basis of class, age, roll, marks"), order: str = Query('asc', description = "Choose order: asc or desc")):

    valid_fields = [ "age","student_class","roll","Math","English","Science",]

    if sorted_by not in valid_fields:
        raise HTTPException(status_code = 404, detail = f"Invalid field, Select from {valid_fields}")

    # for order
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code = 404, detail = f'Choose between asc or desc')
    
    data = load_data()

    if order == 'asc':
        sorted_data = list(data.values())


        sorted_data.sort(key = lambda x: x[sorted_by]) 
        
    else:
        sorted_data = list(data.values())
        sorted_data.sort(key = lambda x: x[sorted_by], reverse=True) 

    return sorted_data

##################

# post
@app.post("/create")
def create_student(student: Student):
    data = load_data()
    if student.id in data:
        raise HTTPException(status_code = 400, detail = f'Student id already exists')

    # student_id = student.id  # object er vhitore thaka value call korechi


    data[student.id] = student.model_dump(exclude = ["id"]) # object ke dictionary othoba json e conver kore "model_dump()".  Model_Dump k jdi amra bole dey tomi id take exclude koro tahole she r id ke niye kaj korbe na


    # del data[student_id]["id"] etar jaygay exlude likhe id diye dile kaj hoye jabe

    save_data(data)

    # return "Successfully student created"
    return JSONResponse(status_code = 202, content = {"Massage:" "Student created successfully."})

@app.put("/edit/{student_id}")
def update_student(student_id: str, student: StudentUpdate):
    data = load_data()

    if student_id not in data:
        raise HTTPException(status_code = 404, detail = f"Student not found")

    data[student_id].update(student.model_dump(exclude_unset=True))

    save_data(data)

    return JSONResponse(status_code = 200, content = {"Massage:" "Student updated successfully."})


@app.delete("/delete/{student_id}")
def delete_student(student_id:str):
    data = load_data()
    if student_id not in data:
        raise HTTPException(status_code = 404, detail = "student not found")
    del data[student_id]
    save_data(data)
    return JSONResponse(status_code = 200, content = {"message:" "student deleted successfully."})