#pydantic schema
from pydantic import BaseModel

class ChatRequest(BaseModel):
    question:str
class ChatResponse(BaseModel):
    answer:str
    confidence:float

class UserCreate(BaseModel):
    user_name:str
    email:str
    password:str

class UserResponse(BaseModel):
    id:int
    user_name:str
    email:str
    class Config:
        orm_mode = True
    

    

    

