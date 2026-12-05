from sqlalchemy import Column, Integer, String, Float, Boolean
from sqlalchemy.orm import relationship
from ..dependencies.database import Base


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    description = Column(String(255), nullable=True)
    price = Column(Float, nullable=False)
    category = Column(String(60), nullable=True)
    is_available = Column(Boolean, default=True, nullable=False)

    order_items = relationship("OrderItem", back_populates="menu_item")
