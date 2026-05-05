from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.controllers import major_controller

router = APIRouter(prefix="/major", tags=["Majors"])


class MajorCreate(BaseModel):
    name:       str
    created_by: int

class MajorUpdate(BaseModel):
    name:   str
    status: bool


@router.get("/")
def list_majors(db: Session = Depends(get_db)):
    return major_controller.get_majors(db)


@router.get("/{major_id}")
def get_major(major_id: int, db: Session = Depends(get_db)):
    try:
        return major_controller.get_major(db, major_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_major(data: MajorCreate, db: Session = Depends(get_db)):
    try:
        return major_controller.add_major(db, data.name, data.created_by)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{major_id}")
def update_major(major_id: int, data: MajorUpdate, db: Session = Depends(get_db)):
    try:
        return major_controller.edit_major(db, major_id, data.name, data.status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{major_id}")
def delete_major(major_id: int, db: Session = Depends(get_db)):
    try:
        return major_controller.remove_major(db, major_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))