from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.product import Product
from schemas.product_schema import ProductCreate

def create_product(db: Session, data: ProductCreate):
    if data.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")
    if data.stock < 0:
        raise HTTPException(status_code=400, detail="Stock cannot be negative")
    existing = db.query(Product).filter(Product.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Product already exists")
    product = Product(**data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_product(db: Session, product_id: int):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def get_all_products(db: Session):
    return db.query(Product).all()