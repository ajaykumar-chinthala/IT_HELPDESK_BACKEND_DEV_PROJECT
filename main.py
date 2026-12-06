from fastapi import FastAPI

from database import Base,engine

from routes import users,tickets,comments

from Models import Users,Tickets,Comments


app=FastAPI()


app.include_router(users.router)
app.include_router(tickets.router)
app.include_router(comments.router)


Base.metadata.create_all(bind=engine)

@app.get("/")
def home_page():
    return {
        "msg":"home page"
    }