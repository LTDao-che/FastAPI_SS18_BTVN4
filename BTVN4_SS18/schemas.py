from pydantic import BaseModel


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: str


class CourseStudentsResponse(BaseModel):
    course_id: int
    course_name: str
    total_students: int
    students: list[StudentResponse]