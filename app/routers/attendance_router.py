from datetime import date
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.attendance import AttendanceStatus
from app.controllers.attendance_controller import (
    record_attendance,
    correct_attendance,
    remove_attendance,
    fetch_by_class,
    fetch_by_student,
    fetch_percentage,
)
from pydantic import BaseModel

router = APIRouter(prefix="/attendance", tags=["Attendance"])


# ── Schemas ───────────────────────────────────────────────────────────────────

class AttendanceCreate(BaseModel):
    student_id: int
    class_id: int
    teacher_id: int
    date: date
    status: AttendanceStatus
    note: str | None = None


class AttendanceUpdate(BaseModel):
    status: AttendanceStatus
    note: str | None = None


class AttendanceResponse(BaseModel):
    id: int
    student_class_id: int
    teacher_id: int
    date: date
    status: AttendanceStatus
    note: str | None

    class Config:
        from_attributes = True


class AttendancePercentageResponse(BaseModel):
    student_id: int
    class_id: int
    total_sessions: int
    present: int
    absent: int
    late: int
    percentage: float


# ── Routes ────────────────────────────────────────────────────────────────────

@router.post("/", response_model=AttendanceResponse, status_code=201)
def create(payload: AttendanceCreate, db: Session = Depends(get_db)):
    return record_attendance(payload, db)


@router.put("/{attendance_id}", response_model=AttendanceResponse)
def update(attendance_id: int, payload: AttendanceUpdate, db: Session = Depends(get_db)):
    return correct_attendance(attendance_id, payload, db)


@router.delete("/{attendance_id}", status_code=204)
def delete(attendance_id: int, db: Session = Depends(get_db)):
    remove_attendance(attendance_id, db)


@router.get("/class/{class_id}", response_model=list[AttendanceResponse])
def by_class(
    class_id: int,
    date: date | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return fetch_by_class(class_id, date, db)


@router.get("/student/{student_id}", response_model=list[AttendanceResponse])
def by_student(
    student_id: int,
    class_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return fetch_by_student(student_id, class_id, db)


@router.get("/percentage", response_model=AttendancePercentageResponse)
def percentage(
    student_id: int = Query(...),
    class_id: int = Query(...),
    db: Session = Depends(get_db),
):
    return fetch_percentage(student_id, class_id, db)