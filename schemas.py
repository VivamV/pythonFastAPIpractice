#Like DTO / validation layer (Zod equivalent)

from pydantic import BaseModel

class CartCreate(BaseModel):
    product_name: str
    price: float

class CartResponse(CartCreate):
    id: int

    class Config:
        from_attributes = True
