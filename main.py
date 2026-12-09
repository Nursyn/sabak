from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Қабылданатын деректердің құрылымы
class Item(BaseModel):
    name: str
    price: float

# Деректерді уақытша сақтайтын тізім (сервер өшкенше сақталады)
items: list[Item] = []

@app.get("/")
def read_root():
    return {"status": "ok"}

# POST арқылы жаңа дерек жіберу
@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return {"message": "Дерек қосылды", "data": item}

# GET арқылы барлық сақталған деректі алу
@app.get("/items")
def get_items():
    return {"items": items, "count": len(items)}