from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..dependencies.database import get_db
from ..controllers import customer_orders as controller
from ..schemas import order as schema

router = APIRouter(prefix="/customer-orders", tags=["Customer Orders"])


@router.post("/", response_model=schema.OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(request: schema.OrderCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)


@router.get("/", response_model=list[schema.OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return controller.read_all(db=db)


@router.get("/{order_id}", response_model=schema.OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db=db, order_id=order_id)


@router.put("/{order_id}", response_model=schema.OrderResponse)
def update_order(order_id: int, request: schema.OrderCreate, db: Session = Depends(get_db)):
    return controller.update(db=db, order_id=order_id, request=request)


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, order_id=order_id)