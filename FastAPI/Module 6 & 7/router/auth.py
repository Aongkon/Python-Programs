from fastapi import FastAPI, APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from table import Users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from database import SessionLocal
from typing import Annotated

# app = FastAPI()
router = APIRouter()

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated = 'auto')

class CreateUsers(BaseModel):  ## data validation er jonno eta kora hoise
    # int : str
    email : str
    username : str
    firstname : str
    lastname : str
    password : str
    # is_active : bool
    role : str



# ekhane get_db fun call kore database open kora hoy
def get_bd():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_bd)]


# @router.get('/auth')
# def authentication():
#     return {'user' : 'authenticated'}



@router.post('/createuser')
def create_user(db : db_dependency, new_user : CreateUsers):

    # user_model = Users(**new_user.model_dump()) ---> # ----->  new_user ke model_dump kore dictionary banalam. kinto ekhane dump kore rakha jabe na karon eta rivet property tai ekhane manual vhabe ekta ekta kore kora database e dewa lagbe. r password hashing kore then add kora lagbe

    user_model = Users(
        email = new_user.email,
        username = new_user.username,
        firstname = new_user.firstname,
        lastname = new_user.lastname,
        has_password = bcrypt_context.hash(new_user.password), # evabe amra password hash kore nite pari ete kew r password dekhte pabe na plus kew ey hash_password ke d-hash o korte parbe na | eta onk jotil hash algorithm
        is_active = True,
        role = new_user.role
    )



    db.add(user_model) # ey 2 ta line er maddhome database e data add kora hoy
    db.commit()
    return JSONResponse(status_code = 201, content = {'massage' : 'User created successfully'})
    # return user_model