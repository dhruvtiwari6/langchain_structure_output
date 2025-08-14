from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: int = 32 #setting up default value
    surname: Optional[str] = None
    email:Optional[EmailStr] = None
    cgpa: float = Field(gt=0, lt=10, default=5)


# new_student = {"name" : 32}                                                                    # will give error in validation

new_student = {"name" : "Dhruv Tiwari", "surname" : 41}  
student = Student(**new_student)
print(student)
