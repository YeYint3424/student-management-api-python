from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Semester(Base):
    __tablename__ = "semesters"

    id         = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name       = Column(String(100), nullable=False)
    status     = Column(Boolean, default=True)
    major_id   = Column(Integer, ForeignKey("majors.id"), nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    creator = relationship("User", back_populates="semesters")
    major   = relationship("Major", back_populates="semesters")
    students = relationship("Student", back_populates="semester")