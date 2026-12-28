from fastapi import FastAPI

from app.database.init_db import create_tables
from app.routers import products, supplies

app = FastAPI(title='Inventory App')
app.include_router(products.router)
app.include_router(supplies.router)

@app.on_event('startup')
def startup():
  create_tables()