from typing import Optional

from pydantic import BaseModel


class ProductCreate(BaseModel):
    name: str
    code: str
    price: int
    category: str

class ProductResponse(ProductCreate):
    id: int
    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[int] = None
    category: Optional[str] = None