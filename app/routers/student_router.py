from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import date
from app.db.database import get_db
from app.controllers import student_controller

router = APIRouter(prefix="/student", tags=["Students"])


class StudentCreate(BaseModel):
    dob:         date
    user_id:     int
    address:     Optional[str] = None
    phone:       Optional[str] = None
    major_id:    Optional[int] = None
    semester_id: Optional[int] = None


class StudentUpdate(BaseModel):
    dob:         date
    status:      bool
    address:     Optional[str] = None
    phone:       Optional[str] = None
    major_id:    Optional[int] = None
    semester_id: Optional[int] = None


@router.get("/")
def list_students(db: Session = Depends(get_db)):
    return student_controller.get_students(db)


@router.get("/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    try:
        return student_controller.get_student(db, student_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_student(data: StudentCreate, db: Session = Depends(get_db)):
    try:
        return student_controller.add_student(
            db, data.dob, data.user_id, data.address,
            data.phone, data.major_id, data.semester_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{student_id}")
def update_student(student_id: int, data: StudentUpdate, db: Session = Depends(get_db)):
    try:
        return student_controller.edit_student(
            db, student_id, data.dob, data.status, data.address,
            data.phone, data.major_id, data.semester_id
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    try:
        return student_controller.remove_student(db, student_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))