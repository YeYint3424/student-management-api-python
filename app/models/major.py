from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Major(Base):
    __tablename__ = "majors"

    id         = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name       = Column(String(100), nullable=False)
    status     = Column(Boolean, default=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    creator  = relationship("User", back_populates="majors")
    semesters = relationship("Semester", back_populates="major") 
    students = relationship("Student", back_populates="major")
