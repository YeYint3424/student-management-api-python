from sqlalchemy.orm import Session
from app.services import student_class_service


def enroll_student(student_id: int, class_id: int, db: Session):
    return student_class_service.enroll_student(student_id, class_id, db)


def unenroll_student(student_id: int, class_id: int, db: Session):
    student_class_service.unenroll_student(student_id, class_id, db)


def list_classes_for_student(student_id: int, db: Session):
    return student_class_service.get_classes_by_student(student_id, db)


def list_students_in_class(class_id: int, db: Session):
    return student_class_service.get_students_by_class(class_id, db)