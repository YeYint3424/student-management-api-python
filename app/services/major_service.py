from sqlalchemy.orm import Session
from app.models.major import Major


def get_all_majors(db: Session):
    return db.query(Major).all()


def get_major_by_id(db: Session, major_id: int):
    return db.query(Major).filter(Major.id == major_id).first()


def create_major(db: Session, name: str, created_by: int):
    major = Major(name=name, created_by=created_by, status=True)
    db.add(major)
    db.commit()
    db.refresh(major)
    return major


def update_major(db: Session, major_id: int, name: str, status: bool):
    major = get_major_by_id(db, major_id)
    if not major:
        return None
    major.name   = name
    major.status = status
    db.commit()
    db.refresh(major)
    return major


def delete_major(db: Session, major_id: int):
    major = get_major_by_id(db, major_id)
    if not major:
        return None
    db.delete(major)
    db.commit()
    return major