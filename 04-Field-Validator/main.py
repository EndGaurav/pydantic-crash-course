from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Annotated, List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        valid_domains = ['digitral.com', 'qapilot.com']
        
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise ValueError(f"Invalid email domain. Expected one of: {valid_domains}")
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        if value != "" and value.strip() == "": 
            raise ValueError("Name cannot be empty or blank")
        return value.lower()



patient_1 = {"email": "one@qapilot.com", "name": "GAURVAV", "age": 20, "allergies": ["eggs", "nuts"], "contact_details": {"phone": "1234567890", "address": "123 Main St."}}

def feed(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.contact_details)

obj = Patient(**patient_1)

feed(obj)