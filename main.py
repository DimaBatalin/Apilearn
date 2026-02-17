from fastapi import FastAPI, Query
from classes import Item

app = FastAPI()


@app.get("/test1")
def test1():
    return {"messasge": "testapi"}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}

@app.get("/test2")
def test2(a1: int, a2: int=Query(gt=0, le=10)):
    c = a1 + a2
    return {
        "message": "Hi api",
        "a+b": c
    }