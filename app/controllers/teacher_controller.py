from sqlalchemy.orm import Session
from app.services import teacher_service, user_service
from typing import List, Optional
from datetime import date

def get_teachers(db: Session):
    return teacher_service.get_all_teachers(db)


def get_teacher(db: Session, teacher_id: int):
    teacher = teacher_service.get_teacher_by_id(db, teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    return teacher


def add_teacher(db: Session, dob: date, user_id: int, subjects: Optional[List[int]] = None):
    user = user_service.get_user_by_id(db, user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    existing = teacher_service.get_teacher_by_user_id(db, user_id)
    if existing:
        raise ValueError(f"User {user_id} is already a teacher")
    return teacher_service.create_teacher(db, dob, user_id, subjects)


def edit_teacher(db: Session, teacher_id: int, dob: date, status: bool, subjects: Optional[List[int]] = None):
    teacher = teacher_service.update_teacher(db, teacher_id, dob, status, subjects)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    return teacher


def remove_teacher(db: Session, teacher_id: int):
    teacher = teacher_service.delete_teacher(db, teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")
    return teacher