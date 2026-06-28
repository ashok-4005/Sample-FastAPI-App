from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.product_service import create_product, get_product, get_all_products
from schemas.product_schema import ProductCreate, ProductResponse
from typing import List

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse, status_code=201)
def add_product(data: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, data)

@router.get("/", response_model=List[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return get_all_products(db)

@router.get("/{product_id}", response_model=ProductResponse)
def fetch_product(product_id: int, db: Session = Depends(get_db)):
    return get_product(db, product_id)