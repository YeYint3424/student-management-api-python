from sqlalchemy import Column, Integer, Date, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Student(Base):
    __tablename__ = "students"

    id         = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dob        = Column(Date, nullable=False)
    address    = Column(String(255), nullable=True)
    phone      = Column(String(20),  nullable=True)
    status     = Column(Boolean, default=True)
    user_id    = Column(Integer, ForeignKey("users.id"),    nullable=False)
    major_id   = Column(Integer, ForeignKey("majors.id"),   nullable=True)
    semester_id= Column(Integer, ForeignKey("semesters.id"),nullable=True)

    user     = relationship("User",     back_populates="students")
    major    = relationship("Major",    back_populates="students")
    semester = relationship("Semester", back_populates="students")
    student_classes = relationship("StudentClass", back_populates="student")
