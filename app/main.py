
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello DevOps!",
        "status": "success"
    }

@app.get("/hello/{name}")
def hello(name: str):
    return {
        "message": f"Hello sandeep bhai kaise hai or tera naam ye hai  {name}!",
        "status": "success"
    }
