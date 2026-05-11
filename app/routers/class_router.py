from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.controllers import class_controller

router = APIRouter(prefix="/class", tags=["Classes"])


class ClassCreate(BaseModel):
    name:       str
    subject_id: int
    created_by: int


class ClassUpdate(BaseModel):
    name:       str
    status:     bool
    subject_id: int


class TeacherAssign(BaseModel):
    teacher_id: int


@router.get("/")
def list_classes(db: Session = Depends(get_db)):
    return class_controller.get_classes(db)


@router.get("/{class_id}")
def get_class(class_id: int, db: Session = Depends(get_db)):
    try:
        return class_controller.get_class(db, class_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_class(data: ClassCreate, db: Session = Depends(get_db)):
    try:
        return class_controller.add_class(db, data.name, data.subject_id, data.created_by)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{class_id}")
def update_class(class_id: int, data: ClassUpdate, db: Session = Depends(get_db)):
    try:
        return class_controller.edit_class(db, class_id, data.name, data.status, data.subject_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{class_id}")
def delete_class(class_id: int, db: Session = Depends(get_db)):
    try:
        return class_controller.remove_class(db, class_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# ── Class-Teacher ──────────────────────────────────────────
@router.get("/{class_id}/teachers")
def list_class_teachers(class_id: int, db: Session = Depends(get_db)):
    try:
        return class_controller.get_class_teachers(db, class_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/{class_id}/teachers", status_code=201)
def assign_teacher(class_id: int, data: TeacherAssign, db: Session = Depends(get_db)):
    try:
        return class_controller.assign_teacher_to_class(db, class_id, data.teacher_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{class_id}/teachers/{teacher_id}")
def remove_teacher(class_id: int, teacher_id: int, db: Session = Depends(get_db)):
    try:
        return class_controller.remove_teacher_from_class(db, class_id, teacher_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))