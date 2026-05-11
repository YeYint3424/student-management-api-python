from datetime import date
from sqlalchemy.orm import Session
from app.services import attendance_service


def record_attendance(payload, db: Session):
    return attendance_service.create_attendance(
        student_id=payload.student_id,
        class_id=payload.class_id,
        teacher_id=payload.teacher_id,
        attendance_date=payload.date,
        attendance_status=payload.status,
        note=payload.note,
        db=db,
    )


def correct_attendance(attendance_id: int, payload, db: Session):
    return attendance_service.update_attendance(
        attendance_id=attendance_id,
        attendance_status=payload.status,
        note=payload.note,
        db=db,
    )


def remove_attendance(attendance_id: int, db: Session):
    attendance_service.delete_attendance(attendance_id, db)


def fetch_by_class(class_id: int, attendance_date: date | None, db: Session):
    return attendance_service.get_attendance_by_class(class_id, attendance_date, db)


def fetch_by_student(student_id: int, class_id: int | None, db: Session):
    return attendance_service.get_attendance_by_student(student_id, class_id, db)


def fetch_percentage(student_id: int, class_id: int, db: Session):
    return attendance_service.get_attendance_percentage(student_id, class_id, db)