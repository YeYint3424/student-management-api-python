from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    status = Column(Boolean, default=True)

    majors = relationship("Major", back_populates="creator")
    semesters = relationship("Semester", back_populates="creator")
    subjects = relationship("Subject", back_populates="creator")
    teachers = relationship("Teacher", back_populates="user")
    classes = relationship("Class", back_populates="creator")
    students = relationship("Student", back_populates="user")