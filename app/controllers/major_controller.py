from sqlalchemy.orm import Session
from app.services import major_service
from app.services import user_service


def get_majors(db: Session):
    return major_service.get_all_majors(db)


def get_major(db: Session, major_id: int):
    major = major_service.get_major_by_id(db, major_id)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    return major


def add_major(db: Session, name: str, created_by: int):
    user = user_service.get_user_by_id(db, created_by)
    if not user:
        raise ValueError(f"User {created_by} not found")
    return major_service.create_major(db, name, created_by)


def edit_major(db: Session, major_id: int, name: str, status: bool):
    major = major_service.update_major(db, major_id, name, status)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    return major


def remove_major(db: Session, major_id: int):
    major = major_service.delete_major(db, major_id)
    if not major:
        raise ValueError(f"Major {major_id} not found")
    return major