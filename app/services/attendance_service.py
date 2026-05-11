from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from fastapi import HTTPException, status
from app.models.attendance import Attendance, AttendanceStatus
from app.models.student_class import StudentClass


def _get_enrollment_or_404(student_id: int, class_id: int, db: Session) -> StudentClass:
    enrollment = (
        db.query(StudentClass)
        .filter_by(student_id=student_id, class_id=class_id)
        .first()
    )
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student is not enrolled in this class.",
        )
    return enrollment


def create_attendance(
    student_id: int,
    class_id: int,
    teacher_id: int,
    attendance_date: date,
    attendance_status: AttendanceStatus,
    note: str | None,
    db: Session,
) -> Attendance:
    enrollment = _get_enrollment_or_404(student_id, class_id, db)

    duplicate = (
        db.query(Attendance)
        .filter_by(student_class_id=enrollment.id, date=attendance_date)
        .first()
    )
    if duplicate:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Attendance already recorded for this student on this date.",
        )

    record = Attendance(
        student_class_id=enrollment.id,
        teacher_id=teacher_id,
        date=attendance_date,
        status=attendance_status,
        note=note,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def update_attendance(
    attendance_id: int,
    attendance_status: AttendanceStatus,
    note: str | None,
    db: Session,
) -> Attendance:
    record = db.query(Attendance).filter_by(id=attendance_id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attendance record not found.",
        )
    record.status = attendance_status
    record.note = note
    db.commit()
    db.refresh(record)
    return record


def delete_attendance(attendance_id: int, db: Session) -> None:
    record = db.query(Attendance).filter_by(id=attendance_id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attendance record not found.",
        )
    db.delete(record)
    db.commit()


def get_attendance_by_class(
    class_id: int,
    attendance_date: date | None,
    db: Session,
) -> list[Attendance]:
    query = (
        db.query(Attendance)
        .join(StudentClass, Attendance.student_class_id == StudentClass.id)
        .filter(StudentClass.class_id == class_id)
    )
    if attendance_date:
        query = query.filter(Attendance.date == attendance_date)
    return query.all()


def get_attendance_by_student(
    student_id: int,
    class_id: int | None,
    db: Session,
) -> list[Attendance]:
    query = (
        db.query(Attendance)
        .join(StudentClass, Attendance.student_class_id == StudentClass.id)
        .filter(StudentClass.student_id == student_id)
    )
    if class_id:
        query = query.filter(StudentClass.class_id == class_id)
    return query.all()


def get_attendance_percentage(
    student_id: int,
    class_id: int,
    db: Session,
) -> dict:
    result = (
        db.query(
            func.count().label("total"),
            func.sum(
                case(
                    (Attendance.status == AttendanceStatus.present, 1),
                    (Attendance.status == AttendanceStatus.late, 1),
                    else_=0,
                )
            ).label("attended"),
            func.sum(
                case((Attendance.status == AttendanceStatus.present, 1), else_=0)
            ).label("present_count"),
            func.sum(
                case((Attendance.status == AttendanceStatus.absent, 1), else_=0)
            ).label("absent_count"),
            func.sum(
                case((Attendance.status == AttendanceStatus.late, 1), else_=0)
            ).label("late_count"),
        )
        .join(StudentClass, Attendance.student_class_id == StudentClass.id)
        .filter(
            StudentClass.student_id == student_id,
            StudentClass.class_id == class_id,
        )
        .one()
    )

    total = result.total or 0
    attended = result.attended or 0

    return {
        "student_id": student_id,
        "class_id": class_id,
        "total_sessions": total,
        "present": result.present_count or 0,
        "absent": result.absent_count or 0,
        "late": result.late_count or 0,
        "percentage": round((attended / total) * 100, 2) if total else 0.0,
    }