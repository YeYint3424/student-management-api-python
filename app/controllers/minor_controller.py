from sqlalchemy.orm import Session
from app.services import minor_service, user_service


def get_minors(db: Session):
    return minor_service.get_all_minors(db)


def get_minor(db: Session, minor_id: int):
    minor = minor_service.get_minor_by_id(db, minor_id)
    if not minor:
        raise ValueError(f"Minor {minor_id} not found")
    return minor


def add_minor(db: Session, name: str, created_by: int):
    user = user_service.get_user_by_id(db, created_by)
    if not user:
        raise ValueError(f"User {created_by} not found")
    return minor_service.create_minor(db, name, created_by)


def edit_minor(db: Session, minor_id: int, name: str, status: bool):
    minor = minor_service.update_minor(db, minor_id, name, status)
    if not minor:
        raise ValueError(f"Minor {minor_id} not found")
    return minor


def remove_minor(db: Session, minor_id: int):
    minor = minor_service.delete_minor(db, minor_id)
    if not minor:
        raise ValueError(f"Minor {minor_id} not found")
    return minor