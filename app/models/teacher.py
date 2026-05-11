from sqlalchemy import Column, Integer, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import JSON
from app.db.database import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dob = Column(Date, nullable=False)
    subjects = Column(JSON, nullable=True)
    status = Column(Boolean, default=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    user = relationship("User", back_populates="teachers")
    class_teachers = relationship("ClassTeacher", back_populates="teacher")
    attendances = relationship("Attendance", back_populates="teacher")
