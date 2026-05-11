from sqlalchemy.orm import Session
from app.models.teacher import Teacher
from typing import List, Optional
from datetime import date

def get_all_teachers(db: Session):
    return db.query(Teacher).all()


def get_teacher_by_id(db: Session, teacher_id: int):
    return db.query(Teacher).filter(Teacher.id == teacher_id).first()


def get_teacher_by_user_id(db: Session, user_id: int):
    return db.query(Teacher).filter(Teacher.user_id == user_id).first()


def create_teacher(db: Session, dob: date, user_id: int, subjects: Optional[List[int]] = None):
    teacher = Teacher(dob=dob, user_id=user_id, subjects=subjects, status=True)
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher


def update_teacher(db: Session, teacher_id: int, dob: date, status: bool, subjects: Optional[List[int]] = None):
    teacher = get_teacher_by_id(db, teacher_id)
    if not teacher:
        return None
    teacher.dob      = dob
    teacher.status   = status
    teacher.subjects = subjects
    db.commit()
    db.refresh(teacher)
    return teacher


def delete_teacher(db: Session, teacher_id: int):
    teacher = get_teacher_by_id(db, teacher_id)
    if not teacher:
        return None
    db.delete(teacher)
    db.commit()
    return teacher