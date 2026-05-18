from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app= FastAPI()

@app.get('/')
def read_root():
    return {'message':'hello world'}

@app.get('/greet')
def greet():
    return {'message':'hello susheel'}


@app.get('/greet/')
def greet_name(name:Optional[str]=None, age:Optional[int]=None):
    return{"message":f"hello {name}, you are {age} years old"}    

class student(BaseModel):
    Name:str
    age:int
    roll:int

@app.post('/student')
def create_student(student:student):
    return{'Name':student.Name, 
           'age':student.age, 
           'roll':student.roll}