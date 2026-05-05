from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.controllers import minor_controller

router = APIRouter(prefix="/minor", tags=["Minors"])


class MinorCreate(BaseModel):
    name:       str
    created_by: int


class MinorUpdate(BaseModel):
    name:   str
    status: bool


@router.get("/")
def list_minors(db: Session = Depends(get_db)):
    return minor_controller.get_minors(db)


@router.get("/{minor_id}")
def get_minor(minor_id: int, db: Session = Depends(get_db)):
    try:
        return minor_controller.get_minor(db, minor_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_minor(data: MinorCreate, db: Session = Depends(get_db)):
    try:
        return minor_controller.add_minor(db, data.name, data.created_by)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{minor_id}")
def update_minor(minor_id: int, data: MinorUpdate, db: Session = Depends(get_db)):
    try:
        return minor_controller.edit_minor(db, minor_id, data.name, data.status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{minor_id}")
def delete_minor(minor_id: int, db: Session = Depends(get_db)):
    try:
        return minor_controller.remove_minor(db, minor_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))