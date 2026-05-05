from sqlalchemy.orm import Session
from app.models.minor import Minor


def get_all_minors(db: Session):
    return db.query(Minor).all()


def get_minor_by_id(db: Session, minor_id: int):
    return db.query(Minor).filter(Minor.id == minor_id).first()


def create_minor(db: Session, name: str, created_by: int):
    minor = Minor(name=name, created_by=created_by, status=True)
    db.add(minor)
    db.commit()
    db.refresh(minor)
    return minor


def update_minor(db: Session, minor_id: int, name: str, status: bool):
    minor = get_minor_by_id(db, minor_id)
    if not minor:
        return None
    minor.name   = name
    minor.status = status
    db.commit()
    db.refresh(minor)
    return minor


def delete_minor(db: Session, minor_id: int):
    minor = get_minor_by_id(db, minor_id)
    if not minor:
        return None
    db.delete(minor)
    db.commit()
    return minor