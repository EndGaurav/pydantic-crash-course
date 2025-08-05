from pydantic import BaseModel, EmailStr
from typing import List, Dict, Optional


class Student(BaseModel):
    name: str
    roll_no: int
    email: EmailStr
    marks: float
    is_pass: bool
    subjects: List[str]
    prev_class_performance: Optional[Dict[str, float]] = None
    
    
    
def feed(student: Student):
    print(student.name)
    print(student.roll_no)
    
student_1 = {
        "name":"Raj",
        "email": "gauyrav@example.com", 
        "roll_no":10,
        "marks": 9.4,
        "is_pass": True,
        "subjects": ["Maths", "Science", "English"],
        "prev_class_performance": {
            "Maths": 9.2,
            "Science": 9.4,
            "English": 9.6
        }
    }

student = Student(**student_1)

feed(student)
