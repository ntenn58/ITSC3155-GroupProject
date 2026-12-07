from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..dependencies.database import get_db
from ..controllers import users as controller
from ..schemas import user as schema

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=schema.UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(request: schema.UserCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)


@router.get("/", response_model=list[schema.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return controller.read_all(db=db)


@router.get("/{user_id}", response_model=schema.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db=db, user_id=user_id)


@router.put("/{user_id}", response_model=schema.UserResponse)
def update_user(user_id: int, request: schema.UserCreate, db: Session = Depends(get_db)):
    return controller.update(db=db, user_id=user_id, request=request)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return controller.delete(db=db, user_id=user_id)