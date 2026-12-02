from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


items: dict[int, Item] = {}
next_item_id = 1


@app.get("/")
def read_root():
    return {"message": "Welcome to the Item API"}

