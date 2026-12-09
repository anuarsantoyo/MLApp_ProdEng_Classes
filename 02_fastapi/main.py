from fastapi import FastAPI

app = FastAPI()

# Basic GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, World!"}



@app.get("/hello")
def read_hello():
    a = 5
    b = 12
    c = a + b
    return {"message": f"How are you? The sum of {a} and {b} is {c}."}


@app.get("/hello")
def read_hello():
    a = 5
    b = 12
    c = a + b
    return {"message": f"How are you? The sum of {a} and {b} is {c}."}



@app.get("/hello")
def read_hello():
    a = 5
    b = 12
    c = a + b
    return {"message": f"How are you? The sum of {a} and {b} is {c}."}