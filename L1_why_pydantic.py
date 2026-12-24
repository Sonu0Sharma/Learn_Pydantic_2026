# Pydantic lets us do the data validation
# without data validation any data type will be passed on, and this is a issue 
# especially if we are passing/inserting the data into database , example =

# ==============================
# function 1 :
def insert_in_db(name, age):
    print(name)
    print(age)
    print("Inserted Sucessfully!")

# here any thing can be passed into database, eg
insert_in_db('naman','fourty')
# issue : now because of this the database is contaminated , and can broke in production
# ==============================

# ==============================
# lets try to fix this by : type_Hinting
# function 2 :
def insert_in_db2(name: str, age: int):
    print(name)
    print(age)
    print("Inserted Sucessfully!")

# here 3rd person will get the hint which datatype is needed in this function
insert_in_db2('parth','45')
# issue : here also anyone - malicious or by mistake can pollute DataBase, our function does not prevents that
# in production that's a loop hole
# ==============================

# ==============================
# lets try to fix this by : conditionals
# function 3 :
def insert_in_db3(name: str, age: int):
    if( type(name)== str and type(age)==int):
        print(name)
        print(age)
        print("Inserted Sucessfully!")
    else:
        raise TypeError("Incorrect DataType.")

# here 3rd person will get the hint which datatype is needed in this function
insert_in_db3('parth','45')

# Now with this we finally fixed the issue , but we sill have a problem
# issue: we cant be doing this throughout whole source code and production, redundecy and mistake
# NOT SCALABLE
# example
# function 4 :
def update_in_db(name: str, age: int):
    if( type(name)== str and type(age)==int):
        print(name)
        print(age)
        print("Updated Sucessfully!")
    else:
        raise TypeError("Incorrect DataType.")

# here 3rd person will get the hint which datatype is needed in this function
insert_in_db3('parth','45')
# we have to do like this for everything, everywhere lile C R U D, 

#====================================
# PROBLEM 1 - Type Validation with Scalability
#====================================

#====================================
# PROBLEM 2 - Data Validation with Scalability
#====================================
# example
# function 5 :
def insert_in_db4(name: str, age: int):
    if( type(name)== str and type(age)==int):
        if(age<0):
            raise ValueError("Age can't be negative")
        else:
            print(name)
            print(age)
            print("Inserted Sucessfully!")
    else:
        raise TypeError("Incorrect DataType.")

# here 3rd person will get the hint which datatype is needed in this function
insert_in_db4('parth','45')
# so this was setting value boundaries, amd we have to do this for every data, like age, phone no, email, etc
# Again this is not a permanent solution and not scalable


# PYDANTIC solves these 2 problems .
# it works in 3 steps:

# 1.Define a Pydantic model - that represents the ideal schema of the data.
# this includes - expected feilds, data type, any validation constraints(like: gt=0 , for positive numbers)

# 2.Instantiae the model with raw data input(usually dictionary or JSON like).
# pydantic will automatically validate the data and coerce it into the correct python types(if possible)

# 3. Pass the validated model object to function or code base to use.

