from fastapi import FastAPI

app = FastAPI()
@app.get("/test1")
def test1():
    return {"messasge": "testapi"}