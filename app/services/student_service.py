from sqlalchemy.orm import Session
from app.models.student import Student
from datetime import date
from typing import Optional


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()


def get_student_by_user_id(db: Session, user_id: int):
    return db.query(Student).filter(Student.user_id == user_id).first()


def create_student(db: Session, dob: date, user_id: int,
                   address: Optional[str] = None, phone: Optional[str] = None,
                   major_id: Optional[int] = None, semester_id: Optional[int] = None):
    student = Student(
        dob=dob, user_id=user_id, address=address,
        phone=phone, major_id=major_id, semester_id=semester_id, status=True
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def update_student(db: Session, student_id: int, dob: date, status: bool,
                   address: Optional[str] = None, phone: Optional[str] = None,
                   major_id: Optional[int] = None, semester_id: Optional[int] = None):
    student = get_student_by_id(db, student_id)
    if not student:
        return None
    student.dob         = dob
    student.status      = status
    student.address     = address
    student.phone       = phone
    student.major_id    = major_id
    student.semester_id = semester_id
    db.commit()
    db.refresh(student)
    return student


def delete_student(db: Session, student_id: int):
    student = get_student_by_id(db, student_id)
    if not student:
        return None
    db.delete(student)
    db.commit()
    return student