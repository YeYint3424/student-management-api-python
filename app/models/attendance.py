from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship, column_property
from sqlalchemy import select, func, case
from app.db.database import Base
import enum

class AttendanceStatus(str, enum.Enum):
    present = "present"
    absent  = "absent"
    late    = "late"

class Attendance(Base):
    __tablename__ = "attendances"

    id               = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_class_id = Column(Integer, ForeignKey("student_classes.id"), nullable=False)
    teacher_id       = Column(Integer, ForeignKey("teachers.id"),        nullable=False)
    date             = Column(Date,    nullable=False)
    status           = Column(Enum(AttendanceStatus), nullable=False)
    note             = Column(Text, nullable=True)

    student_class = relationship("StudentClass", back_populates="attendances")
    teacher       = relationship("Teacher",      back_populates="attendances")

    @property
    def attendance_percentage(self) -> float:
        """Computed on the instance — use the helper query below for bulk work."""
        raise NotImplementedError(
            "Call AttendanceService.get_percentage(student_id, class_id, db) instead."
        )