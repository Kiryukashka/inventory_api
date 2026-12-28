from decimal import Decimal

from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Product(Base):
  __tablename__ = 'products'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(nullable=False)
  price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
  quantity: Mapped[int] = mapped_column(nullable=False)