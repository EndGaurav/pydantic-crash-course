from pydantic import BaseModel, Field
from typing import Annotated



class Employee(BaseModel):
    salary: float = Field(description="Salary should be between 15000 and 200000")
    # strict is ragarding data type not it's value.
    is_married: Annotated[bool, Field(default=False, strict=True, description="Is married?") ]
    
def feed(employee: Employee):
    print(employee.salary)
    
    
sourav = {"salary": 1000.0}

sourab_obj = Employee(**sourav)

feed(sourab_obj)