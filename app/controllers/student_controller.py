from sqlalchemy.orm import Session
from app.services import student_service, user_service, major_service, semester_service
from datetime import date
from typing import Optional


def get_students(db: Session):
    return student_service.get_all_students(db)


def get_student(db: Session, student_id: int):
    student = student_service.get_student_by_id(db, student_id)
    if not student:
        raise ValueError(f"Student {student_id} not found")
    return student


def add_student(db: Session, dob: date, user_id: int,
                address: Optional[str] = None, phone: Optional[str] = None,
                major_id: Optional[int] = None, semester_id: Optional[int] = None):
    user = user_service.get_user_by_id(db, user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")

    existing = student_service.get_student_by_user_id(db, user_id)
    if existing:
        raise ValueError(f"User {user_id} is already a student")

    if major_id:
        major = major_service.get_major_by_id(db, major_id)
        if not major:
            raise ValueError(f"Major {major_id} not found")

    if semester_id:
        semester = semester_service.get_semester_by_id(db, semester_id)
        if not semester:
            raise ValueError(f"Semester {semester_id} not found")

    return student_service.create_student(db, dob, user_id, address, phone, major_id, semester_id)


def edit_student(db: Session, student_id: int, dob: date, status: bool,
                 address: Optional[str] = None, phone: Optional[str] = None,
                 major_id: Optional[int] = None, semester_id: Optional[int] = None):
    if major_id:
        major = major_service.get_major_by_id(db, major_id)
        if not major:
            raise ValueError(f"Major {major_id} not found")

    if semester_id:
        semester = semester_service.get_semester_by_id(db, semester_id)
        if not semester:
            raise ValueError(f"Semester {semester_id} not found")

    student = student_service.update_student(db, student_id, dob, status, address, phone, major_id, semester_id)
    if not student:
        raise ValueError(f"Student {student_id} not found")
    return student


def remove_student(db: Session, student_id: int):
    student = student_service.delete_student(db, student_id)
    if not student:
        raise ValueError(f"Student {student_id} not found")
    return student