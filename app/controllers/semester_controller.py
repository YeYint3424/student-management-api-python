from sqlalchemy.orm import Session
from app.services import semester_service, major_service, user_service


def get_semesters(db: Session):
    return semester_service.get_all_semesters(db)


def get_semesters_by_major(db: Session, major_id: int):
    major = major_service.get_major_by_id(db, major_id)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    return semester_service.get_semesters_by_major(db, major_id)


def get_semester(db: Session, semester_id: int):
    semester = semester_service.get_semester_by_id(db, semester_id)
    if not semester:
        raise ValueError(f"Semester {semester_id} not found")
    return semester


def add_semester(db: Session, name: str, major_id: int, created_by: int):
    user = user_service.get_user_by_id(db, created_by)
    if not user:
        raise ValueError(f"User {created_by} not found")
    major = major_service.get_major_by_id(db, major_id)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    return semester_service.create_semester(db, name, major_id, created_by)


def edit_semester(db: Session, semester_id: int, name: str, status: bool, major_id: int):
    major = major_service.get_major_by_id(db, major_id)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    semester = semester_service.update_semester(db, semester_id, name, status, major_id)
    if not semester:
        raise ValueError(f"Semester {semester_id} not found")
    return semester


def remove_semester(db: Session, semester_id: int):
    semester = semester_service.delete_semester(db, semester_id)
    if not semester:
        raise ValueError(f"Semester {semester_id} not found")
    return semester