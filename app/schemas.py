from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str


class CourseCreate(BaseModel):
    title: str
    instructor: str


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True


class CourseResponse(CourseCreate):
    id: int

    class Config:
        from_attributes = True