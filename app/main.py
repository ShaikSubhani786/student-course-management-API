from fastapi import FastAPI

from app.database import Base, engine
from app.routers import students
from app.routers import courses
from app.routers import enrollments

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Course Management API"
)

app.include_router(students.router)
app.include_router(courses.router)
app.include_router(enrollments.router)


@app.get("/")
def home():
    return {"message": "Student Course Management API"}