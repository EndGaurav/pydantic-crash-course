from pydantic import BaseModel, Field,  computed_field
from typing import Annotated, List, Dict

class Patient(BaseModel):
    name: str
    email: str
    age: int
    weight: float
    height: float
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field
    @property
    # `function name` becomes new computed field of the model
    def bmi(pydantic_model) -> float:
        return round(pydantic_model.weight / (pydantic_model.height ** 2), 2)
        
    
    


patient_1 = {"email": "one@qapilot.com", "name": "GAURVAV", "age": 90, "weight":64, "height": 1.73, "allergies": ["eggs", "nuts"], "contact_details": {"phone": "1234567890", "address": "123 Main St."}}

def feed(patient: Patient):
    print("BMI: ", patient.bmi)
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.contact_details)

obj = Patient(**patient_1)

feed(obj)