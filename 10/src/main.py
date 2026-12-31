from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class Product(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

class ProductOut(Product):
    id: int

@app.post("/product", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):
    global product_id_counter
    created = {
        "id": product_id_counter,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity,
    }
    product_list.append(created)
    product_id_counter += 1
    return {"message": "Product added successfully", "product": created}

@app.get("/products")
def get_products():
    return {"products": product_list}
# END
