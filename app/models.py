#DB   tables
from sqlalchemy import Column, Integer, String,Text
from app.database import Base

class ChatHistory(Base):
    __tablename__="chat_history"
    id=Column(Integer,primary_key=True,index=True)
    user_question=Column(Text)
    bot_answer=Column(Text)

class Users(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    user_name=Column(String,unique=True,index=True)
    email=Column(String,unique=True,index=True)
    hashed_password=Column(String)