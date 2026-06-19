from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter(prefix="/courses", tags=["Courses"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_course(
    course: schemas.CourseCreate,
    db: Session = Depends(get_db)
):
    return crud.create_course(db, course)


@router.get("/")
def get_courses(
    db: Session = Depends(get_db)
):
    return crud.get_courses(db)