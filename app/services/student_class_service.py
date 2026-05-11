from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from app.models.student_class import StudentClass


def enroll_student(student_id: int, class_id: int, db: Session) -> StudentClass:
    existing = (
        db.query(StudentClass)
        .filter_by(student_id=student_id, class_id=class_id)
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student is already enrolled in this class.",
        )
    enrollment = StudentClass(student_id=student_id, class_id=class_id)
    db.add(enrollment)
    try:
        db.commit()
        db.refresh(enrollment)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid student_id or class_id.",
        )
    return enrollment


def unenroll_student(student_id: int, class_id: int, db: Session) -> None:
    enrollment = (
        db.query(StudentClass)
        .filter_by(student_id=student_id, class_id=class_id)
        .first()
    )
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found.",
        )
    db.delete(enrollment)
    db.commit()


def get_classes_by_student(student_id: int, db: Session) -> list[StudentClass]:
    return db.query(StudentClass).filter_by(student_id=student_id).all()


def get_students_by_class(class_id: int, db: Session) -> list[StudentClass]:
    return db.query(StudentClass).filter_by(class_id=class_id).all()


def get_enrollment(student_id: int, class_id: int, db: Session) -> StudentClass:
    enrollment = (
        db.query(StudentClass)
        .filter_by(student_id=student_id, class_id=class_id)
        .first()
    )
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found.",
        )
    return enrollment