from sqlalchemy.orm import Session
from typing import List
from app.models.order import OrderModel
from app.schemas.order_schema import  OrderResponse

from app.schemas.order_item_schema import OrderItemCreate
from app.crud.order_item_crud import create_order_item
from app.schemas.order_item_schema import OrderItemCreate

def create_order(db: Session, order_items: List[OrderItemCreate]) -> OrderResponse:
    print(OrderItemCreate)
    
    total_amount = sum(item.quantity * item.price for item in order_items)
    tax = total_amount *.16
    print(total_amount)

    db_order = OrderModel(total_amount=total_amount - tax, tax=tax)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    for item in order_items:
        create_order_item(db, item,db_order.id)

    return OrderResponse.from_orm(db_order)


def get_order(db: Session, order_id: int) -> OrderResponse | None:

    db_order = db.query(OrderModel).filter(OrderModel.id == order_id).first()
    if db_order:
        return OrderResponse.from_orm(db_order)
    return None
