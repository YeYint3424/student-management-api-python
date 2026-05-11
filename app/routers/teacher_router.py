from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from app.db.database import get_db
from app.controllers import teacher_controller

router = APIRouter(prefix="/teacher", tags=["Teachers"])


class SubjectItem(BaseModel):
    sub_id:   int
    sub_name: str


class TeacherCreate(BaseModel):
    dob:      date
    user_id:  int
    subjects: Optional[List[SubjectItem]] = None


class TeacherUpdate(BaseModel):
    dob:      date
    status:   bool
    subjects: Optional[List[SubjectItem]] = None


@router.get("/")
def list_teachers(db: Session = Depends(get_db)):
    return teacher_controller.get_teachers(db)


@router.get("/{teacher_id}")
def get_teacher(teacher_id: int, db: Session = Depends(get_db)):
    try:
        return teacher_controller.get_teacher(db, teacher_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_teacher(data: TeacherCreate, db: Session = Depends(get_db)):
    try:
        subjects = [s.model_dump() for s in data.subjects] if data.subjects else None
        return teacher_controller.add_teacher(db, data.dob, data.user_id, subjects)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{teacher_id}")
def update_teacher(teacher_id: int, data: TeacherUpdate, db: Session = Depends(get_db)):
    try:
        subjects = [s.model_dump() for s in data.subjects] if data.subjects else None
        return teacher_controller.edit_teacher(db, teacher_id, data.dob, data.status, subjects)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{teacher_id}")
def delete_teacher(teacher_id: int, db: Session = Depends(get_db)):
    try:
        return teacher_controller.remove_teacher(db, teacher_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))