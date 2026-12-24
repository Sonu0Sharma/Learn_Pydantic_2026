from pydantic import BaseModel
from typing import List, Dict, Optional


# step 1 : pydantic model with type validation
# here by default all values are necessary, but we might need some varibales as optional
# for that we use Optional from typing
class Patient(BaseModel):
    name:str
    age:int
    weight:float
    married:Optional[bool] = False
    allergies:Optional[List[str]] = None
    contact:Dict[str,str]


# step 2 : passing raw data into model
patient_info = {'name':'naman',
                'age':'32',
                'weight':75.4,
                'married':True,
                # 'allergies':['pollen','dust'],
                'contact':{'email':'abc@example.com', 'phone_no':'1234567'}}

patient1 = Patient(**patient_info)


# Step 3 : using this valiadted data (pydantic object) in code.
def insert_db(patient:Patient):
    print(patient)
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('inserted sucessfully!')

def update_db(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('updated sucessfully!')

insert_db(patient1)
update_db(patient=patient1)
