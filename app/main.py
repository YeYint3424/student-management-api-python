from fastapi import FastAPI
from app.db.database import engine, Base

# import all models so Base.metadata knows about them
from app.models import (
    user, major, semester, subject, teacher,
    class_model, class_teacher, student,
    student_class, attendance
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="University Management API")

from app.routers import (
    user_router, major_router, semester_router, teacher_router,
    class_router, student_router, enrollment_router, attendance_router
)

app.include_router(user_router.router, prefix="/api")
app.include_router(major_router.router, prefix="/api")
app.include_router(semester_router.router, prefix="/api")
app.include_router(teacher_router.router, prefix="/api")
app.include_router(student_router.router, prefix="/api")
app.include_router(class_router.router, prefix="/api")
app.include_router(enrollment_router.router, prefix="/api")
app.include_router(attendance_router.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "University Management API is running"}