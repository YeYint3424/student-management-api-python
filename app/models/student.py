from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Student(Base):
    __tablename__ = "students"

    id            = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id       = Column(Integer, ForeignKey("users.id"), unique=True)
    student_code  = Column(String(20), unique=True, nullable=False)
    phone         = Column(String(20))
    address       = Column(String(255))
    date_of_birth = Column(Date)
    major         = Column(String(100))
    year_level    = Column(Integer)
    gpa           = Column(String(10), default="0.00")

    user        = relationship("User", back_populates="student")
    enrollments = relationship("Enrollment", back_populates="student")
    grades      = relationship("Grade", back_populates="student")
    attendances = relationship("Attendance", back_populates="student")