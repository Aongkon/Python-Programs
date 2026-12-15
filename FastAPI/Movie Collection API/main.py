from fastapi import FastAPI, Depends, HTTPException, Path, Query
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from pydantic import BaseModel, Field
import models
from models import Movies
from typing import Annotated, Optional
from fastapi.responses import JSONResponse

app = FastAPI()

class Movie(BaseModel):
    title : str
    director : str
    genre :  Annotated[str, Field(..., example = 'action, comedy, drama, thriller')]
    duration: int = Field(gt=0)
    rating: float = Field(gt=0, lt=5)

class MovieUpdate(BaseModel):
    title : Optional[str] = Field(default = None)
    director : Optional[str] = Field(default = None)
    genre : Optional[str] = Field(default = None)
    duration: Optional[int] = Field(default = None)
    rating: Optional[float] = Field(default = None)



# Create database table
models.Base.metadata.create_all(bind = engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]


# read method
@app.get('/')
def get_all_movies(db: db_dependency):
    return db.query(Movies).all()

# specific movie
@app.get('/movie/{movie_id}')
def get_specific_movie(db:db_dependency, movie_id : int = Path(..., description = "Student id of the student", example = "1, 2, 3, . . . .")):

    specific_movie = db.query(Movies).filter(Movies.id == movie_id).first()

    if specific_movie is not None:
        return specific_movie
    else:
        raise HTTPException(status_code = 404, detail = "Movie not found")


# sorting
@app.get("/sort")
def view_sorted_movie(db: db_dependency, sorted_by: str = Query(..., description="Sort on the basis of title, director, genre, duration, rating"), order: str = Query('asc', description="Choose order: asc or desc")):

    valid_fields = ["id", "duration", "rating"] 

    if sorted_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field. Select from {valid_fields}")

    # for order
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Choose between asc or desc")

    # sorting
    if order == 'asc':
        sorted_data = db.query(Movies).order_by(getattr(Movies, sorted_by).asc()).all()

    else:
        sorted_data = db.query(Movies).order_by(getattr(Movies, sorted_by).desc()).all()

    return sorted_data
# http://127.0.0.1:8000/sort?sorted_by=id&order=desc



# create method
@app.post('/create/')
def create_movie(db:db_dependency, new_movie : Movie):
    movie_model = Movies(**new_movie.model_dump())
    db.add(movie_model)
    db.commit()
    return JSONResponse(status_code = 201, content = {'message' : 'Movie created successfully'})



# updated method
@app.put('/edit/{movie_id}')
def update_movie(db : db_dependency, update_movie : MovieUpdate, movie_id : int = Path(..., description = "Movie id of the movie", example = "1, 2, 3, . . . .")):
    movie = db.query(Movies).filter(Movies.id == movie_id).first()
    if movie is None:
        raise HTTPException(status_code = 404, detail = "Movie not found")
    update_movie_data = update_movie.model_dump(exclude_unset = True)

    for key, value in update_movie_data.items():
        setattr(movie, key, value)

    db.commit()
    return JSONResponse(status_code = 200, content = {'massage' : 'Movie updated successfully'})




# delete method 
@app.delete('/delete/{movie_id}')
def delete_movie(db : db_dependency, movie_id : int = Path(..., description = "Movie id of the movie", example = "1, 2, 3, . . . .")):

    movie = db.query(Movies).filter(Movies.id == movie_id).first()

    if movie is None:
        raise HTTPException(status_code = 404, detail = "Movie not found")

    db.query(Movies).filter(Movies.id == movie_id).delete()
    db.commit()
    return JSONResponse(status_code = 200, content = {'massage' : 'Movie deleted successfully'})
