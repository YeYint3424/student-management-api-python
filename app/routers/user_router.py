from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from app.db.database import get_db
from app.controllers import user_controller

router = APIRouter(prefix="/user", tags=["Users"]) 

# Request schemas
class UserCreate(BaseModel):
    name:   str
    email:  EmailStr
    status: bool = True

class UserUpdate(BaseModel):
    name:   str
    email:  EmailStr
    status: bool

class UserRegister(BaseModel):
    name:     str
    email:    EmailStr
    password: str                 


@router.post("/register", status_code=201)
def register_user(data: UserRegister, db: Session = Depends(get_db)):
    try:
        return user_controller.register_user(db, data.name, data.email, data.password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def list_users(db: Session = Depends(get_db)):
    return user_controller.get_users(db)

@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    try:
        return user_controller.get_user(db, user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/", status_code=201)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    return user_controller.add_user(db, data.name, data.email, data.status)

@router.put("/{user_id}")
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    try:
        return user_controller.edit_user(db, user_id, data.name, data.email, data.status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    try:
        return user_controller.remove_user(db, user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))