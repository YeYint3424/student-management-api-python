from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.controllers import subject_controller

router = APIRouter(prefix="/subject", tags=["Subjects"])


class SubjectCreate(BaseModel):
    name:       str
    created_by: int


class SubjectUpdate(BaseModel):
    name:   str
    status: bool


@router.get("/")
def list_subjects(db: Session = Depends(get_db)):
    return subject_controller.get_subjects(db)


@router.get("/{subject_id}")
def get_subject(subject_id: int, db: Session = Depends(get_db)):
    try:
        return subject_controller.get_subject(db, subject_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_subject(data: SubjectCreate, db: Session = Depends(get_db)):
    try:
        return subject_controller.add_subject(db, data.name, data.created_by)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{subject_id}")
def update_subject(subject_id: int, data: SubjectUpdate, db: Session = Depends(get_db)):
    try:
        return subject_controller.edit_subject(db, subject_id, data.name, data.status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{subject_id}")
def delete_subject(subject_id: int, db: Session = Depends(get_db)):
    try:
        return subject_controller.remove_subject(db, subject_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))