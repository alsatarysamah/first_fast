from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import Union
from app.config.db import engine, Base, SessionLocal
from app.models.item import ItemModel
from app.models.order import OrderModel

from pydantic import BaseModel

app = FastAPI()
Base.metadata.create_all(bind=engine)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None


@app.post("/items/")
def create_item(item: Item, db: Session = Depends(get_db)):
    db_item = ItemModel(name=item.name, price=item.price, is_offer=item.is_offer)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@app.get("/items/{item_id}")
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ItemModel).filter(ItemModel.id == item_id).first()
    if not item:
        return {"error": "Item not found"}
    return item
