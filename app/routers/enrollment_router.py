from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.controllers.student_class_controller import (
    enroll_student,
    unenroll_student,
    list_classes_for_student,
    list_students_in_class,
)
from pydantic import BaseModel

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])


class EnrollRequest(BaseModel):
    student_id: int
    class_id: int


class EnrollResponse(BaseModel):
    id: int
    student_id: int
    class_id: int

    class Config:
        from_attributes = True


@router.post("/", response_model=EnrollResponse, status_code=201)
def enroll(payload: EnrollRequest, db: Session = Depends(get_db)):
    return enroll_student(payload.student_id, payload.class_id, db)


@router.delete("/{student_id}/{class_id}", status_code=204)
def unenroll(student_id: int, class_id: int, db: Session = Depends(get_db)):
    unenroll_student(student_id, class_id, db)


@router.get("/student/{student_id}", response_model=list[EnrollResponse])
def list_classes(student_id: int, db: Session = Depends(get_db)):
    return list_classes_for_student(student_id, db)


@router.get("/class/{class_id}", response_model=list[EnrollResponse])
def list_students(class_id: int, db: Session = Depends(get_db)):
    return list_students_in_class(class_id, db)