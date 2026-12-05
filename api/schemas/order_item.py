from pydantic import BaseModel, ConfigDict


class OrderItemBase(BaseModel):
    order_id: int
    menu_item_id: int
    quantity: int
    unit_price: float


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemResponse(OrderItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)