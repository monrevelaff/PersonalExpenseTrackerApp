from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

@app.get("/")
def home():
    return {"message": "This is the home page of the application. Welcome!"}

@app.get("/transactions/{id}")
def read_transaction(id: int, q: str | None = None):
    return{"id" : id, "q": q}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return{"item_name": item.name, "item_id": item_id, "item_price": item.price}