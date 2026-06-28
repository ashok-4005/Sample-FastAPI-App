from fastapi import FastAPI
from database import Base, engine
from routes import customer_routes, product_routes, order_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-Commerce Order Management System", version="1.0.0")

app.include_router(customer_routes.router)
app.include_router(product_routes.router)
app.include_router(order_routes.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}