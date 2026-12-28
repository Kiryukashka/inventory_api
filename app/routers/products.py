from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import db_create
from app.models.product import Product
from app.schemas.product import ProductCreate

router = APIRouter(prefix='/products')

@router.post('')
def create_product(product: ProductCreate, db: Session = Depends(db_create)):
  new_product = Product(**product.model_dump())
  
  db.add(new_product)
  db.commit()
  db.refresh(new_product)
  
  return new_product

@router.get('')
def get_products(db: Session = Depends(db_create)):
  products = db.query(Product).all()
  
  return products

@router.get('/{product_id}')
def get_product(product_id: int, db: Session = Depends(db_create)):
  product = db.query(Product).filter(Product.id == product_id).first()
  
  if product is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  return product

@router.delete('/{product_id}')
def delete_product(product_id: int, db: Session = Depends(db_create)):
  product = db.query(Product).filter(Product.id == product_id).first()
  
  if product is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  db.delete(product)
  db.commit()
  
  return {'message': 'Product deleted'}