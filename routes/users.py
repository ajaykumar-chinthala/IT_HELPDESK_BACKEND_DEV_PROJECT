from fastapi import APIRouter,Body,Depends,HTTPException,status
from sqlalchemy.orm import Session
from dependencies import get_db
from Models import Users
from pydantic import BaseModel,EmailStr,Field

router=APIRouter()


class User(BaseModel):
    name:str | None = Field(default=None,max_length=300,min_length=2) 
    email:EmailStr | None = Field(default=None,max_length=300,min_length=12)
    password:str | None = Field(default=None,max_length=400,min_length=8) 
    role:str | None = Field(default=None,max_length=100,min_length=2)   


class Userput(BaseModel):
    name: str = Field(max_length=300, min_length=2)
    email: EmailStr
    password: str = Field(max_length=400, min_length=8)
    role: str = Field(max_length=100, min_length=2)

@router.get("/users")
def get_users(db:Session=Depends(get_db)):
    all_users=db.query(Users).all()
    print(all_users)

    if all_users==[]:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Users Not Found")
    return{
        "msg":"All Users",
        "data":all_users
    }

@router.post("/users")
def Create_user(data=Body(),db:Session=Depends(get_db)):
    user_obj=User(
        name=data["name"],
        email=data["email"],
        password=data["password"],
        role=data["role"]
    )

    user=Users(
        name=user_obj.name,
        email=user_obj.email,
        password=user_obj.password,
        role=user_obj.role
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return{
        "msg":"User got created successfully",
        "data":user
    }

@router.get("/users/{user_id}")
def get_specific_user(user_id:int,db:Session=Depends(get_db)):
    user=db.query(Users).filter(
        Users.id==user_id
    ).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User Is Not Found with This Id")

    return {
        "msg":"The User Found",
        "data":user
    }


@router.delete("/users/{user_id}")
def delete_particular_user(user_id:int,db:Session=Depends(get_db)):
    user=db.query(Users).filter(
        Users.id==user_id
    ).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User Is Not Found with This Id")

    db.delete(user)
    db.commit()

    return {
        "msg":"The User Deleted Successfully",
        "data":user
    }


@router.put("/users/{user_id}")
def Upadte_User_details(user_id:int,data=Body(),db:Session=Depends(get_db)):

    user_by_id=db.query(Users).filter(
        Users.id==user_id
    ).first()
                                             
                                  
    valid_user=Userput(                    #if i put data:Userput=Body() then i no need to #write all sied section just write 
        name=data["name"],                 ##<=== valid_user=data.model_dump()
        email=data["email"],
        password=data["password"],
        role=data["role"]
    )

    user_by_id.name=valid_user.name
    user_by_id.email=valid_user.email        #insted of this i write
    user_by_id.password=valid_user.password   #for key,value in valid_user.items():
    user_by_id.role=valid_user.role            #  setarr(user_by_id,key,value)

    db.commit()
    db.refresh(user_by_id)

    return {
        "msg":"User Details Updated Successfully",
        "data":user_by_id
    }


@router.patch("/users/{user_id}")
def update_specific_details(user_id:int,data:User=Body(),db:Session=Depends(get_db)):
    user_by_id=db.query(Users).filter(
        Users.id==user_id
    ).first()


    if user_by_id is None:
            raise HTTPException(status_code=404,detail="User Is Not Found with This Id")

    valid_user=data.model_dump(exclude_unset=True)


    for key,value in valid_user.items():
        setattr(user_by_id,key,value)

    db.commit()
    db.refresh(user_by_id)

    return {
        "msg":"The Update Successfull",
        "data":user_by_id
    }

    

    

    


   