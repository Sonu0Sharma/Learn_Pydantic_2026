from pydantic import BaseModel, EmailStr, Field, computed_field
from typing import List, Dict

# COMPUTED FEILD
# Used to add a calculated property to a Pydantic model, derived from existing fields, without requiring the user to provide it as input.
# does not takes any parameter
# used in combination with @property decorator

# Return type annotation is a must :
# 1. def func()-> float     ,tells Pydantic that this computed field returns a float.
# 2. Alternatively, you can specify return_type=float inside @computed_field.

# - field_validator → Validates individual fields.
# - model_validator → Validates the entire model.
# - computed_field → Calculates additional fields automatically.

# @property -> It allows us to access a method like an ordinary attribute (without parentheses), even though Python executes the method behind the scenes.
# - Without @property → patient.calculate_bmi()
# - With @property → patient.calculate_bmi




# pydantic model class
class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int
    weight:float = Field(default=90, description="Give weight in kg")
    height:float = Field(default=1.8, description="Give height in m")
    married:bool
    allerges:List[str] = Field(default=None, max_length=5)
    contact_details:Dict[str,str]


    # computed field (syntax)
    @computed_field(return_type=float)
    @property
    def bmi(self):
        bmi = round(self.weight/(self.height**2),2)
        return bmi




# data
patient_info ={
    'name':'Alex',
    'email':'abc@google.com',
    'age':32,
    'weight':72.6,
    'married':True,
    'contact_details':{'phone':'12345'}
}



# object creation
patient1 = Patient(**patient_info)
# function making with pydantic validated data
def insert_db(patient:Patient):
    print(patient)
    print(patient.bmi)
    print("""
    ======================
    inserted sucessfully!
    ======================
    """)
# calling func
insert_db(patient1)