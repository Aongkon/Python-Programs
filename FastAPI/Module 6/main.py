from fastapi import FastAPI
import table
from database import engine
app = FastAPI()
table.Base.metadata.create_all(bind = engine)