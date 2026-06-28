from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.order import Order, OrderItem
from models.product import Product
from models.customer import Customer
from schemas.order_schema import OrderCreate

def create_order(db: Session, data: OrderCreate):
    customer = db.query(Customer).filter(Customer.id == data.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    if not data.items:
        raise HTTPException(status_code=400, detail="Order must have at least one item")
    order = Order(customer_id=data.customer_id, status="pending", total_amount=0.0)
    db.add(order)
    db.flush()
    total = 0.0
    for item in data.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        product.stock -= item.quantity
        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=product.price
        )
        db.add(order_item)
        total += product.price * item.quantity
    order.total_amount = total
    db.commit()
    db.refresh(order)
    return order

def get_order(db: Session, order_id: int):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

def get_all_orders(db: Session):
    return db.query(Order).all()