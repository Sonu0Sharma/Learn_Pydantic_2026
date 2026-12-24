from pydantic import BaseModel, Field, AnyUrl, EmailStr, field_validator
from typing import Optional, Annotated, List, Dict

# FIELD VALIDATION
# field_validator   ->  is used for 2 things:
#       1.  Custom data validation on feild
#       2.  Transformation of data on feild

# @field_validator, you're essentially writing a normal class method using @classmethod.
# 1. Registers the method with Pydantic:     It tells Pydantic which field this method is responsible for validating.
# 2. Controls execution:     Pydantic automatically invokes this method during the model's validation process, when data is passed to create a model instance.
# 3. Handles the returned value:     Whatever value your validator returns becomes the validated (or transformed) value of that field. If it raises a ValueError, validation fails.



# let's suppose the hospital has ties with hdfc and icici bank, and give free aid to there employes.

# making class (inheritance) from pydantic Basemodel class
class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool
    allergies: Optional[List[str]] = None
    email: EmailStr
    contact: Dict[str, str]

    # we don't have to invoke the function(classmethod), it will be done by ---> @field_validator()
    # we will pass the variable name in string form as parameter in ---> @field_validator('varibale'), and that will be later passed to class method function

    # 1.  Custom data validation on feild
    @field_validator('email')
    @classmethod
    def emial_validator(cls, value):
        valid_domains = ['hdfc.com','icici.com']
        # abc@example.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value

    
    # 2.  Transformation of data on feild
    @field_validator('name')
    @classmethod
    def tranform_name(cls, value):
        return value.upper()


# @field_validator has 2 commonly used modes:
#   1. mode='before' – Validates or transforms the raw input data before Pydantic performs its standard type validation and conversion.
#   2. mode='after' – Validates or transforms the value after Pydantic has performed its standard type validation and conversion. (Default mode)

# the raw value of data before type conversion that pydantic do, which we can stop using - feild(strict=True)

    @field_validator('age', mode='before')
    @classmethod
    def validate_age(cls, value):
        if (0<value<101):
            return value
        else:
            raise ValueError('Age should be in between 0 to 100')
















# making a dictionary with all details needed in class
patient_info = {
    'name':'naman',
    # 'age':'30',
    'age':30,
    'weight':60,
    'married':True,
    # 'email':'abc@example.com',
    'email':'abc@hdfc.com',
    'contact':{'phone no':'1234567'}
    }


# making object instance from our class as passing the data
patient_1 = Patient(**patient_info)


# making function and passing the data
def insert_db(patient:Patient):
    print(patient)
    print("""
    ======================
    inserted sucessfully!
    ======================
    """)


# calling func
insert_db(patient_1)