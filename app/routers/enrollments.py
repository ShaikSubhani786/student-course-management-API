from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def enroll_student(
    enrollment: schemas.EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return crud.enroll_student(db, enrollment)