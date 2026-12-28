from app.database.connection import engine

from app.database.connection import Base

def create_tables():
  Base.metadata.create_all(bind=engine)