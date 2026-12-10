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

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return {"message": "Product not found"}

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product update successfully"
    return "No product found"   

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Producr delete successfully"
    return "No Product Found"           

