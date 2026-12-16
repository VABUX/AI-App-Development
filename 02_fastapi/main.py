import fastapi
from pydantic import BaseModel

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

class InputText(BaseModel):
    text: str

@app.post("/text")
def create_text(input_text: InputText):
    new_text = input_text.text.upper()
    return {"message": new_text}

@app.post("/translate")
def translate_text(input_text: InputText):
    new_text = input_text.text
    x = "aeiou"  
    y = "uoiea"
    z = "!,.?:"
    mytable = str.maketrans(x, y, z)
    # mytable = str.maketrans("A", "E")
    return {"message": new_text.translate(mytable)}