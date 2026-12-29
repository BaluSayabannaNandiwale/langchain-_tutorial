"""Pydantic Demo example."""

from pydantic import BaseModel,EmailStr, Field
from typing import Optional

class student(BaseModel):
    name:str='balu'
    age:Optional[int]=None
    email:EmailStr
    cgpa:float=Field(gt=0,lt=0,default=5,description="a decimal value ")


new_student={'age':'32','email':'abd@gmail.com'}

student=student(**new_student)

student_dict=dict(student)

print(student_dict['age'])

student_json=student.model.dump_json()
