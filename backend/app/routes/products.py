from fastapi import APIRouter
from app.schemas.products import Product

router = APIRouter(prefix="/products", tags=["Products"])

products = []

# Get All Products
@router.get("")
def get_products():
    return products

@router.post("")
def create_product(product: Product):
    match product.category:
        case "Electronics" | "Clothing" | "Books":
            products.append(product.model_dump())
            return product
        case _:
            return {"error": "Invalid category. Must be Electronics, Clothing, or Books."}
@router.get("/{product_id}")
def search_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}

@router.put("/{product_id}")
def update_product(product_id: int, updated_product: Product):
    for product in products:
        if product["id"] == product_id:
            updated_data = updated_product.model_dump()
            updated_data["id"] = product_id
            product.update(updated_data)
            return product
    return {"error": "Product not found"}

@router.delete("/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Product deleted"}
    return {"error": "Product not found"}