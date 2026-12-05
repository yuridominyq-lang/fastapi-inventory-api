from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas.products import Product

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://inventory-api-frontend-zeta.vercel.app/"],
    allow_methods=["*"],
    allow_headers=["*"],
)

products = []

# Get All Products
@app.get("/products")
def get_products():
    return products

@app.post("/products")
def create_product(product: Product):
    match product.category:
        case "Electronics" | "Clothing" | "Books":
            products.append(product.model_dump())
            return product
        case _:
            return {"error": "Invalid category. Must be Electronics, Clothing, or Books."}
@app.get("/products/{product_id}")
def search_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):
    for product in products:
        if product["id"] == product_id:
            updated_data = updated_product.model_dump()
            updated_data["id"] = product_id
            product.update(updated_data)
            return product
    return {"error": "Product not found"}

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Product deleted"}
    return {"error": "Product not found"}
