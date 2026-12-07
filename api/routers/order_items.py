from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..dependencies.database import get_db
from ..controllers import order_items as controller
from ..schemas import order_item as schema

router = APIRouter(prefix="/order-items", tags=["Order Items"])


@router.post("/", response_model=schema.OrderItemResponse, status_code=status.HTTP_201_CREATED)
def create_order_item(request: schema.OrderItemCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)


@router.get("/", response_model=list[schema.OrderItemResponse])
def get_order_items(db: Session = Depends(get_db)):
    return controller.read_all(db=db)


@router.get("/{item_id}", response_model=schema.OrderItemResponse)
def get_order_item(item_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db=db, item_id=item_id)


@router.put("/{item_id}", response_model=schema.OrderItemResponse)
def update_order_item(item_id: int, request: schema.OrderItemCreate, db: Session = Depends(get_db)):
    return controller.update(db=db, item_id=item_id, request=request)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order_item(item_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, item_id=item_id)