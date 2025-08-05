from pydantic import BaseModel, Field,  model_validator
from typing import Annotated, List, Dict

class Patient(BaseModel):
    name: str
    email: str
    age: int
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode="after")
    def validate_emergency_contact(cls, pydantic_model):
        if pydantic_model.age > 60 and "emergency_contact" not in pydantic_model.contact_details:
            raise ValueError("Emergency contact is required for patients over 60 years old.")
        return pydantic_model
    
   


patient_1 = {"email": "one@qapilot.com", "name": "GAURVAV", "age": 90, "allergies": ["eggs", "nuts"], "contact_details": {"phone": "1234567890", "address": "123 Main St."}}

def feed(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.contact_details)

obj = Patient(**patient_1)

feed(obj)