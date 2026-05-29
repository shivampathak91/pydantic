from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)
#  model_dump_json() method is used to serialize the model to a JSON string.
# temp = patient1.model_dump(include=['name', 'age'])
# temp = patient1.model_dump(exclude=['name', 'age'])
# temp = patient1.model_dump(exclude=['address': {'city'}])
temp = patient1.model_dump(exclude_unset=True)
# patient banate time gender field ko set nahi kiya tha, to wo exclude_unset=True ke wajah se exclude ho jayega, agar exclude_unset=False karte to wo include hota.
print(temp)
print(type(temp))