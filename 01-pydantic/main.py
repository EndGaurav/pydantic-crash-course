from pydantic import BaseModel

class Student(BaseModel):
    name: str
    roll_no: int
   
     
def feed(student: Student):
    print(student.name)
    print(student.roll_no)
    
student_1 = {
        "name":"Raj", 
        "roll_no":10
    }

student = Student(**student_1)

feed(student)
