from fastapi import FastAPI
from app.db.database import engine, Base

from app.models.user    import User
from app.routers import user_router

from app.models.major import Major
from app.routers import major_router   
from app.routers import semester_router
from app.routers import minor_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="University Management API")
app.include_router(major_router.router, prefix="/api")
app.include_router(user_router.router, prefix="/api")
app.include_router(semester_router.router, prefix="/api")
app.include_router(minor_router.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "University Management API is running"}