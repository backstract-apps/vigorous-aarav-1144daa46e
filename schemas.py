from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    student_id_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    status: Optional[str]=None


class ReadStudents(BaseModel):
    student_id_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    name: Optional[str]=None
    code: Optional[str]=None
    credits: Optional[float]=None


class ReadCourses(BaseModel):
    name: Optional[str]=None
    code: Optional[str]=None
    credits: Optional[float]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: int
    course_id: int
    enrollment_date: Optional[Any]=None
    grade: Optional[str]=None


class ReadEnrollments(BaseModel):
    student_id: int
    course_id: int
    enrollment_date: Optional[Any]=None
    grade: Optional[str]=None
    class Config:
        from_attributes = True




class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[str]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    name: Optional[str]=None
    code: Optional[str]=None
    credits: Optional[Any]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    student_id_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    student_id_number: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    code: Optional[str]=None
    credits: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEnrollmentsStudentId(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[str]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True

