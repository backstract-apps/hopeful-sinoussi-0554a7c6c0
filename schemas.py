from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Courses(BaseModel):
    id: int
    course_name: Optional[str]=None
    duration: Optional[Union[int, float]]=None


class ReadCourses(BaseModel):
    id: int
    course_name: Optional[str]=None
    duration: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    id: int
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None


class ReadStudents(BaseModel):
    id: int
    name: Optional[str]=None
    age: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostCourses(BaseModel):
    id: Any = Field(...)
    course_name: Optional[str]=None
    duration: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Any = Field(...)
    course_name: Optional[str]=None
    duration: Optional[Any]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    age: Optional[Any]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    age: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
