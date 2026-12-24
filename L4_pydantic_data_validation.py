from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

# Annotated comes from Python's typing module. 
# It allows you to attach additional metadata to an existing type without changing the type itself.
# Syntax-      Annotated[actual_type, metadata]
# we can also add multiple metadata from multiple libralies using Annotated, 
# Intresting usecase of Annotated - creating reusable datatype with custom data and metadata



                # from pydantic import BaseModel, Field
                # from typing import Annotated

                # ProductName = Annotated[str, Field(min_length=3, max_length=50)]

                # class Product(BaseModel):
                #     name: ProductName

                # class Category(BaseModel):
                #     name: ProductName






# Pydantic allows auto-type conversion for some data types, like if we pass 70.2 as string '70.2' 
# , Pydantic automatically converts this string to float value, 

# but if there is some risk we can stop this conversion by - Field(strict=True)



# For DATA VALIDATION, there are 2 types of data validation:

#   1.  CUSTOM DATA FORMATS -> for data validation -[like email(EmailStr), url(AnyUrl)]
#   2.  BOUNDRIES FOR DATA -> set rules and limits for a data using -[Feild (gt, ge, lt, le, max_length)]
#                         |-> Field function is also used to add metadata to variables, so it shows in API docs



# step 1 : pydantic model with type validation
class Patient(BaseModel):
    #name:str = Field(max_length=50)         # string boundaries
    name: Annotated[str, Field(max_length=50, title="Name of the patient", description='Name should be under 50 characters', examples=['Naman','Parth'])]
    linkedin:AnyUrl
    age:int = Field(ge=0, lt=200)           # multiple boundaries
    weight:float = Field(gt=0, strict=True)              # single bound
    married:Optional[bool] = False
    #allergies: Optional[List[str]] = Field(default=None, max_length=5)      # setting default value and bound both
    allergies: Annotated[Optional[List[str]],Field(default=None, max_length=5)] # same result, no change, just another way
    disease: List[str] = Field(default=None, max_length=5, title="patient's disease", description="enter any past or current record of diseases")
    email:EmailStr
    contact:Dict[str,str]

# - in disease feild- None as the default because Pydantic does not validate default values by default.
# - But explicitly passing disease=None will fail because List[str] doesn't allow None.
# - Optional[List[str]] accepts explicit None too.





# step 2 : passing raw data into model
patient_info = {'name':'naman',
                'age':'32',
                'weight':75.4,
                'married':True,
                # 'allergies':['pollen','dust'],
                'contact':{'phone_no':'1234567'},
                'email':'abc@example.com',
                'linkedin':'https://linkedin.com/SonuSharma1000'}

patient1 = Patient(**patient_info)







# Step 3 : using this valiadted data (pydantic object) in code.
def insert_db(patient:Patient):
    print(patient)
    print('inserted sucessfully!')

# function call
insert_db(patient1)

