from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI()

# Sample Data
products = [
    {"id": 1, "name": "Mouse", "price": 500},
    {"id": 2, "name": "Keyboard", "price": 1000},
    {"id": 3, "name": "Pen", "price": 20},
    {"id": 4, "name": "Notebook", "price": 100},
]

# Q1: Get all products
@app.get("/products")
def get_products():
    return products

# Q2: Search product
@app.get("/search")
def search_product(keyword: str):
    return [p for p in products if keyword.lower() in p["name"].lower()]

# Q3: Sort products by price
@app.get("/sort")
def sort_products():
    return sorted(products, key=lambda x: x["price"])

# Q4: Pagination problem
@app.get("/page")
def paginate(page: int = 1, limit: int = 2):
    start = (page - 1) * limit
    return products[start:start+limit]

# Q5: Create new product
class Product(BaseModel):
    id: int
    name: str
    price: float

@app.post("/add-product")
def add_product(product: Product):
    products.append(product.dict())
    return {"message": "Product added", "product": product}