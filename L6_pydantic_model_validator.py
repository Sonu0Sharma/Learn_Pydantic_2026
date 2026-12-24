from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import List, Dict



# MODEL VALIDATION - if we want to do custom validation on multiple feilds together ,
# scenario - if age >60, i.e. senior person, so there should be an emegency contact in contact_details, if not then we will not create patient

# - @field_validator → Validates or transforms an individual field.
# - @model_validator → Validates or transforms the entire model, allowing you to access and compare multiple fields together.

# @model_validator → does not take any field, because its applied validation on entire model at once
# @model_validator → only takes one parameter -> mode='after'/'before'/'wrap
# - before → Raw input validation.
# - after → Validated model validation.
# - wrap → Full control over the validation process (before, after, or around validation).


# methods for each mode (this is convention not hard rule):
# - before → Use @classmethod, parameter cls.
# - after → Use normal method, parameter self.
# - wrap → Generally use @classmethod, parameters cls, data, handler.

# pydantic model class
class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int
    weight:float
    married:bool
    allerges:List[str] = Field(default=None, max_length=5)
    contact_details:Dict[str,str]


    
    @model_validator(mode='after')
    @classmethod
    def validate_emerency_contact(cls, model):
        if (model.age >= 60) and ('emergency' not in model.contact_details):
            raise ValueError('Patients older than 59 must have emergency contact')
        else:
            return model




# data
patient_info ={
    'name':'Alex',
    'email':'abc@google.com',
    # 'age':32,
    'age':62,
    'weight':72.6,
    'married':True,
    'contact_details':{
        'phone':'12345',
        'emergency':'67890'
    }
}



# object creation
patient1 = Patient(**patient_info)
# function making with pydantic validated data
def insert_db(patient:Patient):
    print(patient)
    print("""
    ======================
    inserted sucessfully!
    ======================
    """)
# calling func
insert_db(patient1)


