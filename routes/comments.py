from fastapi import APIRouter,Body,Depends,HTTPException
from sqlalchemy.orm import Session
from Models import Comments,Tickets,Users
from pydantic import BaseModel,Field
from dependencies import get_db

router=APIRouter()

class Cmnts(BaseModel):
    user_id:int=Field(gt=0)
    message :str=Field(min_length=10,max_length=200)

class PutCmnts(BaseModel):
    message :str=Field(min_length=10,max_length=200)



@router.get("/tickets/{tick_id}/comments")
def get_comments(tick_id:int,db:Session=Depends(get_db)):
    
    ticket=db.query(Tickets).filter(
         Tickets.id==tick_id
    ).first()

    if ticket is None:
        raise HTTPException(status_code=404,detail="No Comments Found Yet")

    all_comments=db.query(Comments).filter(
         Comments.ticket_id==tick_id
    ).all()

    if all_comments==[] or all_comments is None:
        raise HTTPException(status_code=404, detail="No Comments Found Yet")
    
    return {
        "msg":"All Comments",
        "data":all_comments
    }


@router.post("/tickets/{tick_id}/comments")
def create_comments(tick_id:int,data:Cmnts=Body(),db:Session=Depends(get_db)):

    ticket=db.query(Tickets).filter(
        Tickets.id==tick_id
    ).first()
    
    if ticket is None:
        raise HTTPException(status_code=404,detail="Ticket Not Found With Entered Id")

    user=db.query(Users).filter(
        Users.id==data.user_id
    ).first()

    if user is None:
            raise HTTPException(status_code=404,detail="User Not Found With Entered Id")

    comment=Comments(
       ticket_id=tick_id,
       user_id=data.user_id,
       message=data.message
      )

   
    db.add(comment)
    db.commit()
    db.refresh(comment)

    return {
        "msg":"The Comment Created Successfully",
        "data":comment
    }


@router.get("/comments/{comm_id}")
def get_particular_cmnt(comm_id:int,db:Session=Depends(get_db)):
    comment=db.query(Comments).filter(
         Comments.id==comm_id
    ).first()

    if comment is None:
         raise HTTPException(status_code=404,detail="No Comment Found With Ented Id")

    return {
        "msg":"The Comment Found",
        "data":comment
    }


@router.delete("/comments/{comm_id}")
def del_cmnt(comm_id:int,db:Session=Depends(get_db)):
    comment=db.query(Comments).filter(
        Comments.id==comm_id
    ).first()

    if not comment:
        raise HTTPException(status_code=404,detail="Comment Not Found")

    db.delete(comment)
    db.commit()

    return {
        "msg":"comment Deleted Succesfully",
        "data":comment
    }

@router.put("/comments/{comm_id}")
def change_cmt_details(comm_id:int,data:PutCmnts=Body(),db:Session=Depends(get_db)):
    comment=db.query(Comments).filter(
        Comments.id==comm_id
    ).first()

    if not comment:
        raise HTTPException(status_code=404,detail="Comment Not Found")

    comment.message=data.message

    db.commit()
    db.refresh(comment)

    return{
        "msg":"Comment Updated Successfully",
        "data":comment
    }




     