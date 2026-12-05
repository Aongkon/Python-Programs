from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def main():
    return "Hello World"

@app.get("/about")
def about():
    return "Hello from about page"