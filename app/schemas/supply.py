from pydantic import BaseModel


class SuppliesCreate(BaseModel):
  product_id: int
  quantity: int