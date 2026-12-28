from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import ForeignKey, Numeric, create_engine
from sqlalchemy.orm import Session, sessionmaker, DeclarativeBase, Mapped, mapped_column
from pydantic import BaseModel
from decimal import Decimal

DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/inventory_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
  pass

class Product(Base):
  __tablename__ = 'products'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(nullable=False)
  price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
  quantity: Mapped[int] = mapped_column(nullable=False)

class Supply(Base):
  __tablename__ = 'supplies'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  product_id: Mapped[int] = mapped_column(ForeignKey('products.id', ondelete="CASCADE",), nullable=False)
  quantity: Mapped[int] = mapped_column(nullable=False)
  
Base.metadata.create_all(bind=engine)

class ProductCreate(BaseModel):
  title: str
  price: Decimal
  quantity: int
  
class SuppliesCreate(BaseModel):
  product_id: int
  quantity: int
  
app = FastAPI(title='Inventory App')

def db_create():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()
    
@app.post('/products')
def create_product(product: ProductCreate, db: Session = Depends(db_create)):
  new_product = Product(**product.model_dump())
  
  db.add(new_product)
  db.commit()
  db.refresh(new_product)
  
  return new_product

@app.get('/products')
def get_products(db: Session = Depends(db_create)):
  products = db.query(Product).all()
  
  return products

@app.get('/products/{product_id}')
def get_product(product_id: int, db: Session = Depends(db_create)):
  product = db.query(Product).filter(Product.id == product_id).first()
  
  if product is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  return product

@app.delete('/products/{product_id}')
def delete_product(product_id: int, db: Session = Depends(db_create)):
  product = db.query(Product).filter(Product.id == product_id).first()
  
  if product is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  db.delete(product)
  db.commit()
  
  return {'message': 'Product deleted'}

@app.post('/supplies')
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

@app.get('/products/{product_id}/supplies')
def get_supply(product_id: int, db: Session = Depends(db_create)):
  supply = db.query(Supply).filter(Supply.product_id == product_id).all()
  
  if supply is None:
    raise HTTPException(status_code=404, detail='Product not found')
  
  return supply