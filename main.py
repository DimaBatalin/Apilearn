import random, math
from enum import Enum
from storage import CinemaManagerJSON
from fastapi import FastAPI, Query
from classes import SelectPlace

app = FastAPI()
_placesManager = CinemaManagerJSON()

places = _placesManager._load_places()

@app.get("/places")
def places():
    pls = _placesManager._load_places()
    answer = []
    for i, item in enumerate(pls, 1):
        answer.append({f"Ряд {i}": str(item)})
    return answer
    


@app.post("/places")
def select_places(place: SelectPlace):
    try:
        if _placesManager.book_place(place.row - 1, place.column - 1):
            return f"Место {place.row - 1, place.column - 1} забронированно"
        else:
            return f"Место уже забронированно"
    except:
        return "Неизвестная ошибка"
