from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.controllers import semester_controller

router = APIRouter(prefix="/semester", tags=["Semesters"])


class SemesterCreate(BaseModel):
    name:       str
    major_id:   int
    created_by: int


class SemesterUpdate(BaseModel):
    name:     str
    status:   bool
    major_id: int


@router.get("/")
def list_semesters(db: Session = Depends(get_db)):
    return semester_controller.get_semesters(db)


@router.get("/major/{major_id}")
def list_semesters_by_major(major_id: int, db: Session = Depends(get_db)):
    try:
        return semester_controller.get_semesters_by_major(db, major_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{semester_id}")
def get_semester(semester_id: int, db: Session = Depends(get_db)):
    try:
        return semester_controller.get_semester(db, semester_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/", status_code=201)
def create_semester(data: SemesterCreate, db: Session = Depends(get_db)):
    try:
        return semester_controller.add_semester(db, data.name, data.major_id, data.created_by)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{semester_id}")
def update_semester(semester_id: int, data: SemesterUpdate, db: Session = Depends(get_db)):
    try:
        return semester_controller.edit_semester(db, semester_id, data.name, data.status, data.major_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{semester_id}")
def delete_semester(semester_id: int, db: Session = Depends(get_db)):
    try:
        return semester_controller.remove_semester(db, semester_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))