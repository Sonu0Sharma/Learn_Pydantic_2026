from pydantic import BaseModel




# Serialization is the process of converting an object or data structure into a format that can be easily stored or transmitted, such as JSON.
# In Pydantic, serialization means converting a validated Pydantic model instance into a Python dictionary or JSON string.

# 1. model_dump() — converts the model into a Python dictionary
# 2. model_dump_json() — converts the model into a JSON string


# Concept	                Meaning	                        Pydantic
# Serialization	            Model → Dictionary/JSON	        model_dump() / model_dump_json()
# Deserialization	        Input data → Model	            Patient(**data) / Patient.model_validate(data)


# model
class Address(BaseModel):
    city:str
    state:str
    pin:int


class Patient(BaseModel):

    name:str
    gender:str = 'Male'
    age:int
    address:Address

# data
patient_info = {
    "name": "Alex",
    # 'gender':'male',
    "age": 32,
    "address": {
        "city": "Delhi",
        "state": "Delhi",
        "pin": 110001
    }
}


# object instance
patient1 = Patient(**patient_info)
print(patient1)


# Serialization
var1 = patient1.model_dump()
var2=patient1.model_dump_json()

print("=================")
print(var1)
print("=================")
print(type(var1))
print("=================")
print(var2)
print("=================")
print(type(var2))
print("=================")


# python perceive JSON as string.

# model_dump()  --->    also gives you control over exproted data
# 1. include — Export only selected fields

data = patient1.model_dump(include={'name', 'age'})
print(data)

# 2. exclude — Exclude selected fields
data2 = patient1.model_dump(exclude={'gender'})
print(data2)

data3 = patient1.model_dump(exclude={'address' : ['state']})
print(data3)

data4 = patient1.model_dump(exclude={'address'})
print(data4)

# 3. exclude_unset — Exclude fields that weren't explicitly provided
# so the default values from feild are not exported

print(patient1.model_dump(exclude_unset=True))
print(patient1.model_dump(exclude_unset=False))








# Use this convention:
# - Patient(**data) — when you're manually creating an object using dictionary unpacking or keyword arguments.
# - Patient.model_validate(data) — when receiving dictionaries from APIs, databases, files, or other external sources.    Accepts dictionary directly
# - Patient.model_validate_json(json_data) — when receiving JSON strings.\

# patient2 = Patient.model_validate(joint_info)

# - @field_validator → How should this field be validated?
# - @model_validator → How should the entire model be validated?
# - model_validate() → Validate this input data and create a model instance.
