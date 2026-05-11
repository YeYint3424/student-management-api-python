from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class ClassTeacher(Base):
    __tablename__ = "class_teachers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    class_id = Column(Integer, ForeignKey("classes.id"),   nullable=False)
    teacher_id = Column(Integer, ForeignKey("teachers.id"),  nullable=False)

    class_  = relationship("Class",   back_populates="class_teachers")
    teacher = relationship("Teacher", back_populates="class_teachers")