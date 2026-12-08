from fastapi import FastAPI, Path, HTTPException, Body, Query
import json

app = FastAPI()

def load_data():
    with open("books.json", "r") as f:
        data = json.load(f)
    return data

def save_book(book):
    with open("books.json", "w") as f:
        json.dump(book, f) # book add kortese f mane json file er moddhe

@app.get("/")
def main():
    return "this is the book page"

@app.get("/books")
def view_all_books():
    data = load_data()
    return data

@app.get("/books/{book_id}") # parameter e books er por id dile oi id er book asbe
def view_book_by_id(book_id: str = Path(..., description = ("Book id of the book"), example = "B0001")):
    data = load_data()
    if book_id in data:
        return data[book_id]
    else:
        raise HTTPException(status_code = 404, detail = "Book is not found")

@app.post("/create")
def create_book(book: dict = Body()):
    data = load_data()

    book_id = book["id"]
    data[book_id] = book
    del data[book_id]["id"]

    save_book(data)
    return "Book added successfully"

@app.get("/sort")
def view_sorted_books(sorted_by: str = Query(..., description = "Sort on the basis of pages, rating"), order: str = Query("asc", description = "Choose order: asc or desc")):

    valid_fields = ["pages", "rating"]

    if sorted_by not in valid_fields:
        raise HTTPException(status_code = 404, detail = f"Invalid field, Select from {valid_fields}")

    # for oder 
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code = 404, detail = f'Choose between asc or desc')


    data = load_data()
    sorted_data = list(data.values()) # data ta moloto dictionary tai eta ke list e convert kora hoise

    if order == 'asc':
        sorted_data.sort(key = lambda x: x[sorted_by])
    else:
        sorted_data.sort(key = lambda x: x[sorted_by], reverse=True)

    return sorted_data



 # multiple query likhle & ey sign use kore likha lage. ex--> http://127.0.0.1:8000/sort?sorted_by=roll&order=desc

 
 # short version order e anar
    # sort_order = True if order == 'desc' else False
    # sorted_data = list(data.values())
    # sorted_data.sort(key = lambda x: x[sorted_by], reverse=sort_order) 
    # OR