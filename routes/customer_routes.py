from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.customer_service import create_customer, get_customer, get_all_customers
from schemas.customer_schema import CustomerCreate, CustomerResponse
from typing import List

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.post("/", response_model=CustomerResponse, status_code=201)
def add_customer(data: CustomerCreate, db: Session = Depends(get_db)):
    return create_customer(db, data)

@router.get("/", response_model=List[CustomerResponse])
def list_customers(db: Session = Depends(get_db)):
    return get_all_customers(db)

@router.get("/{customer_id}", response_model=CustomerResponse)
def fetch_customer(customer_id: int, db: Session = Depends(get_db)):
    return get_customer(db, customer_id)