from pydantic import BaseModel, EmailStr,Field
from typing import Optional

class Person(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr
    cgpa: float =Field(gt=0,lt=10,default=0,description='A decimal value ')
    
    

new_student=Person(name="John",age='30',email='a4@gmmai.com')

print(new_student)
dixt=dict(new_student)
print(dixt['name'])

student_json=new_student.model_dump_json()
print(student_json)