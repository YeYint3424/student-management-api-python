from sqlalchemy.orm import Session
from app.models.subject import Subject


def get_all_subjects(db: Session):
    return db.query(Subject).all()


def get_subject_by_id(db: Session, subject_id: int):
    return db.query(Subject).filter(Subject.id == subject_id).first()


def create_subject(db: Session, name: str, created_by: int):
    subject = Subject(name=name, created_by=created_by, status=True)
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return subject


def update_subject(db: Session, subject_id: int, name: str, status: bool):
    subject = get_subject_by_id(db, subject_id)
    if not subject:
        return None
    subject.name   = name
    subject.status = status
    db.commit()
    db.refresh(subject)
    return subject


def delete_subject(db: Session, subject_id: int):
    subject = get_subject_by_id(db, subject_id)
    if not subject:
        return None
    db.delete(subject)
    db.commit()
    return subject