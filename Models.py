from sqlalchemy import Column,String,Integer,DateTime,ForeignKey
from database import Base
from datetime import datetime



class Users(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String(300),nullable=False,unique=True)
    password=Column(String(400),nullable=False)
    role=Column(String(100),nullable=False)


class Tickets(Base):
    __tablename__="tickets"
    id=Column(Integer,primary_key=True)
    title=Column(String(300),nullable=False)
    desc=Column(String(1000),nullable=False)
    stage=Column(String(200),nullable=False)
    status=Column(String(300),nullable=False,default="open")
    created_by=Column(Integer, ForeignKey("users.id"),nullable=False)
    assigned_to=Column(Integer,ForeignKey("users.id"),nullable=True)
    created_at=Column(DateTime,default=datetime.now)
    updated_at=Column(DateTime,default=datetime.now,onupdate=datetime.now)


class Comments(Base):
    __tablename__="comments"
    id=Column(Integer,primary_key=True,index=True)
    ticket_id=Column(Integer,ForeignKey("tickets.id"),nullable=False)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    message=Column(String(500),nullable=False)
    created_at=Column(DateTime,default=datetime.now)