# def insert_patient_record(name:str,age:int):
#   if type(name) == str and type(age) == int:
#     print(name)
#     print(age)
#     print("inserted successfully")
#   else:
#     return TypeError("Invalid input type. Name must be a string and age must be an integer.")
  
# insert_patient_record("John Doe", 30)

# def update_patient_record(name:str,age:int):
#   if type(name) == str and type(age) == int:
#     print(name)
#     print(age)
#     print("updated successfully")
#   else:
#     return TypeError("Invalid input type. Name must be a string and age must be an integer.")


from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

# make sure ki class base model import kar rhi ho
class Patient(BaseModel):  
    
    name: Annotated[str, Field(max_length=50,title="Patient Name", description="The full name of the patient", example="John Doe")]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Annotated[int, Field(gt=0, lt=120)]
    weight: Annotated[float, Field(gt=0,strict=True)]
    married: Annotated[bool, Field(default=None, description="Marital status of the patient")]
    allergies:Annotated[Optional[List[str]], Field(default=None,max_length = 5)]
    contact_info: Dict[str, str]

def insert_patient_record(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("inserted successfully")

patient_info = { "name": "John Doe", "email": "johndoe@example.com", "linkedin_url": "https://www.linkedin.com/in/johndoe", "age": 30, "weight": 70.5, "married": False, "allergies": ["pollen", "dust"], "contact_info": {"email": "johndoe@example.com", "phone": "1234567890"} }

patient1 = Patient(**patient_info)

insert_patient_record(patient1)