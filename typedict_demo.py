from typing import TypedDict

class Person(TypedDict):    #it is not a normal class is dictnory
    name: str
    age: int

new_person : Person = {'name' : 'dhruv' , 'age' : 20}  
print(new_person)