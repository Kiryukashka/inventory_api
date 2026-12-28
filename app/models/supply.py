from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Supply(Base):
  __tablename__ = 'supplies'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  product_id: Mapped[int] = mapped_column(ForeignKey('products.id', ondelete="CASCADE",), nullable=False)
  quantity: Mapped[int] = mapped_column(nullable=False)