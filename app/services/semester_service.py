from sqlalchemy.orm import Session
from app.models.semester import Semester


def get_all_semesters(db: Session):
    return db.query(Semester).all()


def get_semesters_by_major(db: Session, major_id: int):
    return db.query(Semester).filter(Semester.major_id == major_id).all()


def get_semester_by_id(db: Session, semester_id: int):
    return db.query(Semester).filter(Semester.id == semester_id).first()


def create_semester(db: Session, name: str, major_id: int, created_by: int):
    semester = Semester(name=name, major_id=major_id, created_by=created_by, status=True)
    db.add(semester)
    db.commit()
    db.refresh(semester)
    return semester


def update_semester(db: Session, semester_id: int, name: str, status: bool, major_id: int):
    semester = get_semester_by_id(db, semester_id)
    if not semester:
        return None
    semester.name     = name
    semester.status   = status
    semester.major_id = major_id
    db.commit()
    db.refresh(semester)
    return semester


def delete_semester(db: Session, semester_id: int):
    semester = get_semester_by_id(db, semester_id)
    if not semester:
        return None
    db.delete(semester)
    db.commit()
    return semester