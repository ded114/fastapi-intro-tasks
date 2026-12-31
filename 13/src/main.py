from fastapi import FastAPI

app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
from fastapi import HTTPException
from pydantic import BaseModel, Field

class ProductSpecifications(BaseModel):
    size: str
    color: str
    material: str

class ProductSpecificationsUpdate(BaseModel):
    size: str | None = None
    color: str | None = None
    material: str | None = None

class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: ProductSpecifications

class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = Field(default=None, gt=0)
    specifications: ProductSpecificationsUpdate | None = None

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

class ProductDetailResponse(BaseModel):
    id: int
    name: str
    price: float
    specifications: ProductSpecifications

@app.post("/products", status_code=201, response_model=ProductDetailResponse)
def create_product(product: ProductCreate):
    global product_id_counter
    created = {
        "id": product_id_counter,
        "name": product.name,
        "price": product.price,
        "specifications": product.specifications.model_dump(),
    }
    product_list.append(created)
    product_id_counter += 1
    return created

@app.get("/products", response_model=list[ProductResponse])
def get_products(min_price: float = 0):
    if min_price < 0:
        raise HTTPException(status_code=422, detail="min_price must be >= 0")
    return [p for p in product_list if p["price"] >= min_price]

@app.patch("/products/{product_id}", response_model=ProductDetailResponse)
def update_product(product_id: int, product: ProductUpdate):
    for p in product_list:
        if p["id"] == product_id:
            update_data = product.model_dump(exclude_unset=True)
            specs = update_data.pop("specifications", None)
            for k, v in update_data.items():
                if v is not None:
                    p[k] = v
            if specs is not None:
                for k, v in specs.items():
                    if v is not None:
                        p["specifications"][k] = v
            return p
    raise HTTPException(status_code=404, detail="Product not found")
# END
