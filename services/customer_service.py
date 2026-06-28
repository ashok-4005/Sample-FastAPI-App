from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.customer import Customer
from schemas.customer_schema import CustomerCreate

def create_customer(db: Session, data: CustomerCreate):
    existing = db.query(Customer).filter(Customer.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    customer = Customer(**data.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

def get_customer(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

def get_all_customers(db: Session):
    return db.query(Customer).all()