from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.order_service import create_order, get_order, get_all_orders
from schemas.order_schema import OrderCreate, OrderResponse
from typing import List

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", response_model=OrderResponse, status_code=201)
def place_order(data: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db, data)

@router.get("/", response_model=List[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    return get_all_orders(db)

@router.get("/{order_id}", response_model=OrderResponse)
def fetch_order(order_id: int, db: Session = Depends(get_db)):
    return get_order(db, order_id)