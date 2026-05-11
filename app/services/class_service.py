from sqlalchemy.orm import Session
from app.models.class_model import Class
from app.models.class_teacher import ClassTeacher


def get_all_classes(db: Session):
    return db.query(Class).all()


def get_class_by_id(db: Session, class_id: int):
    return db.query(Class).filter(Class.id == class_id).first()


def create_class(db: Session, name: str, subject_id: int, created_by: int):
    class_ = Class(name=name, subject_id=subject_id, created_by=created_by, status=True)
    db.add(class_)
    db.commit()
    db.refresh(class_)
    return class_


def update_class(db: Session, class_id: int, name: str, status: bool, subject_id: int):
    class_ = get_class_by_id(db, class_id)
    if not class_:
        return None
    class_.name       = name
    class_.status     = status
    class_.subject_id = subject_id
    db.commit()
    db.refresh(class_)
    return class_


def delete_class(db: Session, class_id: int):
    class_ = get_class_by_id(db, class_id)
    if not class_:
        return None
    db.delete(class_)
    db.commit()
    return class_


# ── Class-Teacher ──────────────────────────────────────────
def get_class_teachers(db: Session, class_id: int):
    return db.query(ClassTeacher).filter(ClassTeacher.class_id == class_id).all()


def assign_teacher(db: Session, class_id: int, teacher_id: int):
    ct = ClassTeacher(class_id=class_id, teacher_id=teacher_id)
    db.add(ct)
    db.commit()
    db.refresh(ct)
    return ct


def remove_teacher(db: Session, class_id: int, teacher_id: int):
    ct = db.query(ClassTeacher).filter(
        ClassTeacher.class_id   == class_id,
        ClassTeacher.teacher_id == teacher_id
    ).first()
    if not ct:
        return None
    db.delete(ct)
    db.commit()
    return ct