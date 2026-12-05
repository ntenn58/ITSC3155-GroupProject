from datetime import datetime
from pydantic import BaseModel, ConfigDict


class OrderBase(BaseModel):
    user_id: int
    status: str = "pending"
    total_price: float = 0.0


class OrderCreate(OrderBase):
    pass


class OrderResponse(OrderBase):
    id: int
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)