import fastapi

app = fastapi.FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/test")
def read_test(name: str, age: int = 1):
    return f"name: {name}, age: {age}"


@app.get("/test/{city}")
def read_test_city(city: str, name: str = ""):
    if name != "":
        name = f", {name}"
    return f"Welcome to {city}{name}"


@app.get("/greeting/{name}")
def greeting(name: str):
    return {"message": f"Hello, {name}!"}