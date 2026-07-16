from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Course, Enrollment, Student


def get_students_by_course(course_id: int, db: Session):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    enrollments = db.query(Enrollment).filter(
        Enrollment.course_id == course_id,
        Enrollment.status.in_(["STUDYING", "COMPLETED"])
    ).all()

    students = []
    student_ids = []

    for enrollment in enrollments:

        student = db.query(Student).filter(
            Student.id == enrollment.student_id,
            Student.status == "ACTIVE"
        ).first()

        if student:

            if student.id not in student_ids:

                student_ids.append(student.id)

                students.append({
                    "id": student.id,
                    "full_name": student.full_name,
                    "email": student.email
                })

    students = sorted(
        students,
        key=lambda x: x["full_name"]
    )

    return {
        "course_id": course.id,
        "course_name": course.name,
        "total_students": len(students),
        "students": students
    }