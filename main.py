from fastapi import FastAPI

from models import Product
app = FastAPI()
products = [
    Product(id=1, name="Keyboard", description="Mechanical keyboard", price=79.99, quantity=10),
    Product(id=2, name="Mouse", description="Wireless mouse", price=29.99, quantity=20),
]

@app.get("/")
def read_root():
    return {"message": "Welcome to the Product API"}

@app.get("/products")
def get_products():
    return products