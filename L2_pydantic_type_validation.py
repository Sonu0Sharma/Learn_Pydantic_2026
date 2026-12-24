from pydantic import BaseModel


# step 1 : pydantic model with type validation
class Patient(BaseModel):
    name:str
    age:int


# step 2 : passing raw data into model
# raw data-
patient_info = {'name':'naman',
                'age':32}

# creating instance and passing data(unpacking dict)
patient1 = Patient(**patient_info)

# Python unpacks the dictionary and passes its entries as individual keyword arguments:
# patient1 = Patient(name='naman', age=32)


# Step 3 : using this valiadted data (pydantic object) in code.

def insert_db(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('inserted sucessfully!')

def update_db(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('updated sucessfully!')

insert_db(patient1)
update_db(patient=patient1)
