from fastapi import APIRouter,Body,Depends,HTTPException,status
from sqlalchemy.orm import Session
from dependencies import get_db
from Models import Tickets,Users
from pydantic import BaseModel,Field
from typing import Literal

router=APIRouter()

class Ticket(BaseModel):
    title: str = Field(min_length=3,max_length=300)
    desc: str = Field(min_length=5,max_length=1000)
    stage: str = Field(min_length=2, max_length=200)
    created_by: int = Field(gt=0)



class Ticketpatch(BaseModel):
    title: str |None = Field(default=None,min_length=3,max_length=300)
    desc: str |None = Field(default=None,min_length=5,max_length=1000)
    stage: str |None = Field(default=None,min_length=2, max_length=200)
    created_by: int |None = Field(default=None,gt=0)
    assigned_to:int |None =Field(default=None,gt=0)
    status: Literal["assigned","in_progress","resolved","closed"] | None = None



@router.get("/tickets")
def get_tickets_page(db:Session=Depends(get_db)):

     all_tickets=db.query(Tickets).all()

     if all_tickets==[]:
          return HTTPException(status_code=404,detail="No Tickets Created Yet")
     return {
        "msg":"All Tickets Information",
        "data":all_tickets
     }


@router.post("/tickets")
def create_tickets(data:Ticket=Body(),db:Session=Depends(get_db)):
     userby_id=db.query(Users).filter(
          Users.id==data.created_by
     ).first()
     print(userby_id.id)
     if userby_id is None:
          raise HTTPException(status_code=404,detail="User Not Found With This Id")
     if userby_id.role !="employee":
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Only Employees Can Create Ticket")
     # valid_ticket=Ticket(
     #      title=data["title"],
     #      desc=data["desc"],
     #      stage=data["stage"],
     #      created_by=data["created_by"]
     # )
 
     # ticket_data=data.model_dump()

     # ticket=Tickets(
     #      title=ticket_data["title"],
     #      desc=ticket_data["desc"],
     #      stage=ticket_data["stage"],
     #      created_by=ticket_data["created_by"]
     # )

     ticket=Tickets(
          title=data.title,
          desc=data.desc,
          stage=data.stage,
          created_by=data.created_by
     )

     db.add(ticket)
     db.commit()
     db.refresh(ticket)

     return {
          "msg":"The Ticket Created Successfully",
          "data":ticket
     }



@router.get("/tickets/{ticket_id}")
def get_one_ticket(ticket_id:int,db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.id==ticket_id
     ).first()

     if ticket is None:
          raise HTTPException(status_code=404,detail="Ticket Not Found With This Id")

     return {
          "msg":"The Single Ticket",
          "data":ticket
     }






@router.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id:int,db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.id==ticket_id
     ).first()

     if ticket is None:
          raise HTTPException(status_code=404,detail="Ticket Not Found With This Id")

     db.delete(ticket)
     db.commit()
     db.refresh(ticket)

     return {
          "msg":"The Single Ticket",
          "data":ticket
     }
      

@router.put("/tickets/{ticket_id}")   
def upate_details(ticket_id:int,data:Ticket=Body(),db:Session=Depends(get_db)):
     ticket_by_id=db.query(Tickets).filter(
          Tickets.id==ticket_id
     ).first()

     if ticket_by_id is None:
          raise HTTPException(status_code=404,detail="Ticket Not Found With This Id")
      
     # updated_ticket=Tickets(**data.model_dump())

     ticket_by_id.title=data.title
     ticket_by_id.desc=data.desc
     ticket_by_id.stage=data.stage
     ticket_by_id.created_by=data.created_by

     db.commit()
     db.refresh(ticket_by_id)

     return{
          "msg":"The Details Updated Successfully",
          "data":ticket_by_id
     }


@router.patch("/router/{ticket_id}")
def update_single_feild(ticket_id:int,data:Ticketpatch=Body(),db:Session=Depends(get_db)):

     ticket_by_id=db.query(Tickets).filter(
          Tickets.id==ticket_id
     ).first()


     if ticket_by_id is None:
          raise HTTPException(status_code=404,detail="Ticket Not Found With This Id")

     updated_ticket=data.model_dump(exclude_unset=True)
     
     for key,val in updated_ticket.items():
          setattr(ticket_by_id,key,val)

     db.commit()
     db.refresh(ticket_by_id)

     return{
          "msg":"Details Updated Successfully",
          "data":ticket_by_id
     }
     

@router.get("/tickets/user/{user_id}")
def get_tickets_by_user(user_id:int,db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.created_by==user_id
     ).first()


     if ticket is None:
          raise HTTPException(status_code=404,detail="Not Ticket Assigned")


     return {
          "msg":"Ticket Found",
          "data":ticket
     }



@router.get("/tickets/status/{status}")
def get_ticket_by_status(status:str,db:Session=Depends(get_db)):

     tickets=db.query(Tickets).filter(
          Tickets.status==status
     ).all()

     if tickets is None:
          raise HTTPException(status_code=404,detail="No Ticket Found")

     return{
          "msg":"Ticket Found",
          "data":tickets
     }


@router.get("/tickets/agent/{agent_id}")
def get_agent_ticket(agent_id:int,db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.assigned_to==agent_id
     ).all()

     if not ticket:
          raise HTTPException(status_code=404,detail="No Ticket Found")

     return {
          "msg":"Ticket Found",
          "data":ticket
     }


@router.patch("/tickets/{tick_id}/assign")
def assigning_ticket(tick_id:int,data:Ticketpatch=Body(),db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.id==tick_id
     ).first()

     if ticket is None:
          raise HTTPException(status_code=404,detail="Ticket Not Found")

     agent=db.query(Users).filter(
          Users.id==data.assigned_to,
          Users.role=="agent"
     ).first()

     if agent is None:
          raise HTTPException(status_code=404,detail="Agent Not Found")

     if ticket.assigned_to=="Null":
          ticket.assigned_to=data.assigned_to
          ticket.status="assigned"
     else:
          raise HTTPException(status_code=status.HTTP_208_ALREADY_REPORTED,detail="Agent Alredy Assigned Your Work In Progress")

     db.commit()
     db.refresh(ticket)

     return{
          "msg":"The ticket assigned to Agent Successfully",
          "data":ticket
     }


@router.patch("/tickets/{ticket_id}/status")
def change_status_to_upd(ticket_id:int,data:Ticketpatch=Body(),db:Session=Depends(get_db)):

     ticket=db.query(Tickets).filter(
          Tickets.id==ticket_id
     ).first()

     if ticket is None:
          raise HTTPException(status_code=404,detail="Ticket is Not Found")

     if ticket.status=="assigned" and ticket.status=="in_progress":
          ticket.status=data.status
     else:
          raise HTTPException(status_code=404,detail="Ticket Not Assigned Yet")

     db.commit()
     db.refresh(ticket)

     return {
          "msg":"The Agent Working On Issue",
          "data":ticket
     }

