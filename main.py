import random, math
from enum import Enum

from fastapi import FastAPI, Query

app = FastAPI()

class UnitTypes(str, Enum):
    fahrenheit = "fahrenheit"
    celsius = "celsius"


# @app.get("/test1")
# def test1():
#     return {"messasge": "testapi"}

# @app.put("/items/{item_id}")
# def update_item(item_id: int, item: Item):
#     return {"item_name": item.name, "item_id": item_id}

# @app.get("/test2")
# def test2(a1: int, a2: int=Query(gt=0, le=10)):
#     c = a1 + a2
#     return {
#         "message": "Hi api",
#         "a+b": c
#     }




@app.get("/about")
def about():
    return {"full_name": "Баталин Дмитрий Андреевич",
            "group": "T-333901-HT",
            "curse": 3,
            "vus_name": "НТИ УРФУ",
            "git": "https://github.com/DimaBatalin"}


@app.get("/rnd")
def rnd(min: int = 1, max: int = 100):
    if max < min:
        t = max 
        max = min
        min = max 
    return random.randint(min, max)


@app.post("/t_square")
def triangle_square(
    a: float = Query(gt=0),
    b: float = Query(gt=0),
    c: float = Query(gt=0)
):
    if not (a + b > c and a + c > b and b + c > a):
        return {
            "status_code": 400,
            "detail": "Треугольник с такими сторонами не существует"
        }

    perimeter = a + b + c
    p = perimeter / 2  
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))

    return {
        "perimeter": perimeter,
        "area": area
    }

@app.get("/convert/{from_unit}/{to_unit}/{value}")
def convert_units(from_unit: UnitTypes, to_unit: UnitTypes, value: float):

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit == to_unit:
        result = value
    elif from_unit == "celsius" and to_unit == "fahrenheit":
        result = value * 9/5 + 32
    elif from_unit == "fahrenheit" and to_unit == "celsius":
        result = (value - 32) * 5/9

    return {
        "from": {
            "value": value,
            "unit": from_unit
        },
        "to": {
            "value": result,
            "unit": to_unit
        }
    }

