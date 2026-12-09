from fastapi import FastAPI

app = FastAPI()

# Basic GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, World!"}



@app.get("/sum")
def read_sum(a: int, b: int):
    c = a + b
    return {"message": f"How are you? The sum of {a} and {b} is {c}."}



@app.get("/greeting/{name}")
def read_greeting(name: str):
    return {"message": f"Hello, {name} how are you!?"}
