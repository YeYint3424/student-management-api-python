from sqlalchemy.orm import Session
from app.services import class_service, user_service, teacher_service
from app.models.subject import Subject


def get_classes(db: Session):
    return class_service.get_all_classes(db)


def get_class(db: Session, class_id: int):
    class_ = class_service.get_class_by_id(db, class_id)
    if not class_:
        raise ValueError(f"Class {class_id} not found")
    return class_


def add_class(db: Session, name: str, subject_id: int, created_by: int):
    user = user_service.get_user_by_id(db, created_by)
    if not user:
        raise ValueError(f"User {created_by} not found")
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise ValueError(f"Subject {subject_id} not found")
    return class_service.create_class(db, name, subject_id, created_by)


def edit_class(db: Session, class_id: int, name: str, status: bool, subject_id: int):
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise ValueError(f"Subject {subject_id} not found")
    class_ = class_service.update_class(db, class_id, name, status, subject_id)
    if not class_:
        raise ValueError(f"Class {class_id} not found")
    return class_


def remove_class(db: Session, class_id: int):
    class_ = class_service.delete_class(db, class_id)
    if not class_:
        raise ValueError(f"Class {class_id} not found")
    return class_


# ── Class-Teacher ──────────────────────────────────────────
def get_class_teachers(db: Session, class_id: int):
    class_ = class_service.get_class_by_id(db, class_id)
    if not class_:
        raise ValueError(f"Class {class_id} not found")
    return class_service.get_class_teachers(db, class_id)


def assign_teacher_to_class(db: Session, class_id: int, teacher_id: int):
    class_ = class_service.get_class_by_id(db, class_id)
    if not class_:
        raise ValueError(f"Class {class_id} not found")

    teacher = teacher_service.get_teacher_by_id(db, teacher_id)
    if not teacher:
        raise ValueError(f"Teacher {teacher_id} not found")

    # check teacher has this class subject in their subjects
    teacher_subject_ids = [s["sub_id"] for s in (teacher.subjects or [])]
    if class_.subject_id not in teacher_subject_ids:
        raise ValueError(f"Teacher {teacher_id} does not teach subject {class_.subject_id}")

    return class_service.assign_teacher(db, class_id, teacher_id)


def remove_teacher_from_class(db: Session, class_id: int, teacher_id: int):
    ct = class_service.remove_teacher(db, class_id, teacher_id)
    if not ct:
        raise ValueError(f"Assignment not found")
    return ct