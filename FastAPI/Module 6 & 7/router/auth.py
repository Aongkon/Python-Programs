from fastapi import FastAPI, APIRouter
from pydantic import BaseModel
from table import Users
from fastapi.responses import JSONResponse

# app = FastAPI()
router = APIRouter()

class CreateUsers(BaseModel):  ## data validation er jonno eta kora hoise
    # int : str
    email : str
    username : str
    firstname : str
    lastname : str
    has_password : str
    # is_active : bool
    role : str



# @router.get('/auth')
# def authentication():
#     return {'user' : 'authenticated'}


@router.post('/createuser')
def create_user(new_user : CreateUsers):

    # user_model = Users(**new_user.model_dump()) ---> # ----->  new_user ke model_dump kore dictionary banalam. kinto ekhane dump kore rakha jabe na karon eta rivet property tai ekhane manual vhabe ekta ekta kore kora database e dewa lagbe. r password hashing kore then add kora lagbe

    user_model = Users(
        email = new_user.email,
        username = new_user.username,
        firstname = new_user.firstname,
        lastname = new_user.lastname,
        has_password = new_user.has_password,
        is_active = True,
        role = new_user.role
    )



    # db.add(user_model) # ey 2 ta line er maddhome database e data add kora hoy
    # db.commit()
    return JSONResponse(status_code = 201, content = {'massage' : 'User created successfully'})