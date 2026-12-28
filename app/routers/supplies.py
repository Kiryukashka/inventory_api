from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import db_create
from app.models.product import Product
from app.models.supply import Supply
from app.schemas.supply import SuppliesCreate

router = APIRouter(prefix='/supplies')

@router.post('')
def create_supply(supply: SuppliesCreate, db: Session = Depends(db_create)):
  product = db.query(Product).filter(Product.id == supply.product_id).first()
  
  if not product:
    raise HTTPException(status_code=404, detail='Product not found')
  
  new_supply = Supply(**supply.model_dump())
  
  db.add(new_supply)
  
  product.quantity = product.quantity + supply.quantity
  
  db.commit()
  db.refresh(product)
  db.refresh(new_supply)
  
  return new_supply

@router.get('/{product_id}/supplies')
def get_supply(product_id: int, db: Session = Depends(db_create)):
  supply = db.query(Supply).filter(Supply.product_id == product_id).all()
  
  if supply is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  return supply