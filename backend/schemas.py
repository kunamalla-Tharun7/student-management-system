from pydantic import BaseModel,EmailStr

class StudentCreate(BaseModel):
    name:str
    age:int
    email:EmailStr
    branch:str

class StudentUpdate(BaseModel):
    name:str
    age:int
    email:EmailStr
    branch:str