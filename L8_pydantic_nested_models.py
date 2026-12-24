from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import List, Dict

# NESTED MODEL:
# A nested model in Pydantic means using one Pydantic model as a field inside another Pydantic model.
# It is useful when your data has a structure within a structure.

# Why use nested models?
# - Structure: Organizes related data into separate models.
# - Validation: Each nested object gets its own validation rules.
# - Reusability: The same Address model can be used in multiple models.
# - Clarity: Makes complex JSON data easier to understand and maintain.



# models
class Address(BaseModel):
    city:str
    state:str
    pin:int


class Patient(BaseModel):

    name:str
    gender:str
    age:int
    address:Address     #so this field is on datatype (another model - Address)





# object creation
# Method 1 : seperate validation of address and patient

# 1. You validate the address separately.
# 2. Pydantic creates an Address instance.
# 3. You pass that instance into Patient.
# 4. Pydantic creates the Patient instance.


# data
address_info = {
    'city':'new delhi',
    'state':'delhi',
    'pin':110022
}

address_1 = Address(**address_info)
print(address_1)
print(type(address_1))


patient_info ={
    'name':'Alex',
    'gender':'male',
    'age':32,
    'address': address_1
}

patient1 = Patient(**patient_info)
print(patient1)


# Method 2 : a single data of nested dictionary

# 1. You pass the complete dictionary.
# 2. Pydantic identifies that address expects an Address model.
# 3. It automatically validates the nested dictionary and creates the Address instance.
# 4. It creates the Patient instance.

joint_info = {
    "name": "Alex",
    'gender':'male',
    "age": 32,
    "address": {
        "city": "Delhi",
        "state": "Delhi",
        "pin": 110001
    }
}

patient2 = Patient(**joint_info)
print(patient2)










# Use this convention:
# - Patient(**data) — when you're manually creating an object using dictionary unpacking or keyword arguments.
# - Patient.model_validate(data) — when receiving dictionaries from APIs, databases, files, or other external sources.    Accepts dictionary directly
# - Patient.model_validate_json(json_data) — when receiving JSON strings.\

# patient2 = Patient.model_validate(joint_info)

# - @field_validator → How should this field be validated?
# - @model_validator → How should the entire model be validated?
# - model_validate() → Validate this input data and create a model instance.