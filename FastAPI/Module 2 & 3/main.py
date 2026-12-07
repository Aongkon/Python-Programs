from fastapi import FastAPI, Path, HTTPException, Query, Body
import json

app = FastAPI()

def load_data():
    with open("students.json", "r") as f:
        data = json.load(f)
    return data

def save_data(data):
    with open("students.json", "w") as f:
        # data = json.load(f)
        json.dump(data, f)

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

@app.get("/sort")
def view_sorted_student(sorted_by: str = Query(..., description = "Sort on the basis of class, age, roll, marks"), order: str = Query('asc', description = "Choose order: asc or desc")):  # ekhane query parameter use korechi to url e oi query ta dile oi basis e sort hobe data

    valid_fields = [ "age","class","roll","Math","English","Science",]

    if sorted_by not in valid_fields:
        raise HTTPException(status_code = 404, detail = f"Invalid field, Select from {valid_fields}")

    # for order
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code = 404, detail = f'Choose between asc or desc')
    
    data = load_data()


    # sort_order = True if order == 'desc' else False
    # sorted_data = list(data.values())
    # sorted_data.sort(key = lambda x: x[sorted_by], reverse=sort_order) 
    # OR

    if order == 'asc':
        sorted_data = list(data.values())

        # data ta dictionary etake list e conver korechi karon list er sort function ta vhalo dictionary er ta complex ekto

        sorted_data.sort(key = lambda x: x[sorted_by]) 
        
        # jetar basis e sort korbo shetai key er vhitor bole dibo. r ekhane amra sort korbo user er input er opor vhitti kore

    else:
        sorted_data = list(data.values())
        sorted_data.sort(key = lambda x: x[sorted_by], reverse=True) 

    return sorted_data


     # multiple query likhle & ey sign use kore likha lage. ex--> http://127.0.0.1:8000/sort?sorted_by=roll&order=desc
    
@app.post("/create")
def create_student(student: dict = Body()):
    data = load_data()

    student_id = student["id"]
    data[student_id] = student
    del data[student_id]["id"]

    save_data(data)

    return "Successfully student created"