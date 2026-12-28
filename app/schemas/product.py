from decimal import Decimal

from pydantic import BaseModel


class ProductCreate(BaseModel):
  title: str
  price: Decimal
  quantity: int