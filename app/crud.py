from . import models

def create_student(db, student):
    db_student = models.Student(
        name=student.name,
        email=student.email
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


def get_students(db):
    return db.query(models.Student).all()


def create_course(db, course):
    db_course = models.Course(
        title=course.title,
        instructor=course.instructor
    )

    db.add(db_course)
    db.commit()
    db.refresh(db_course)

    return db_course


def get_courses(db):
    return db.query(models.Course).all()


def enroll_student(db, enrollment):
    db_enroll = models.Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(db_enroll)
    db.commit()
    db.refresh(db_enroll)

    return db_enroll