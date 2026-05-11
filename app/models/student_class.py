from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.database import Base

class StudentClass(Base):
    __tablename__ = "student_classes"

    id         = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    class_id   = Column(Integer, ForeignKey("classes.id"),  nullable=False)

    __table_args__ = (
        UniqueConstraint("student_id", "class_id", name="uq_student_class"),
    )

    student     = relationship("Student", back_populates="student_classes")
    class_      = relationship("Class",   back_populates="student_classes")
    attendances = relationship("Attendance", back_populates="student_class")