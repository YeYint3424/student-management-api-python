from sqlalchemy.orm import Session
from app.services import subject_service, user_service


def get_subjects(db: Session):
    return subject_service.get_all_subjects(db)


def get_subject(db: Session, subject_id: int):
    subject = subject_service.get_subject_by_id(db, subject_id)
    if not subject:
        raise ValueError(f"subject {subject_id} not found")
    return subject


def add_subject(db: Session, name: str, created_by: int):
    user = user_service.get_user_by_id(db, created_by)
    if not user:
        raise ValueError(f"User {created_by} not found")
    return subject_service.create_subject(db, name, created_by)


def edit_subject(db: Session, subject_id: int, name: str, status: bool):
    subject = subject_service.update_subject(db, subject_id, name, status)
    if not subject:
        raise ValueError(f"subject {subject_id} not found")
    return subject


def remove_subject(db: Session, subject_id: int):
    subject = subject_service.delete_subject(db, subject_id)
    if not subject:
        raise ValueError(f"subject {subject_id} not found")
    return subject