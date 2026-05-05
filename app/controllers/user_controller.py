from sqlalchemy.orm import Session
from app.services import user_service

def get_users(db: Session):
    return user_service.get_all_users(db)

def get_user(db: Session, user_id: int):
    user = user_service.get_user_by_id(db, user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user

def add_user(db: Session, name: str, email: str, status: bool = True):
    return user_service.create_user(db, name, email, status)

def edit_user(db: Session, user_id: int, name: str, email: str, status: bool):
    user = user_service.update_user(db, user_id, name, email, status)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user

def remove_user(db: Session, user_id: int):
    user = user_service.delete_user(db, user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user

def register_user(db: Session, name: str, email: str, password: str):
    existing = user_service.get_user_by_email(db, email)
    if existing:
        raise ValueError(f"Email '{email}' is already registered")
    try:
        return user_service.create_user_with_password(db, name, email, password)
    except ValueError as e:
        raise ValueError(str(e))