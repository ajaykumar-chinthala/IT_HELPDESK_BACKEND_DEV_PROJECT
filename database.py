from sqlalchemy import create_engine,URL
from sqlalchemy.orm import declarative_base,sessionmaker



conn=URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="01082005Ajay",
    host="localhost",
    port=3306,
    database="helpdesk"
)

engine=create_engine(conn)

Base=declarative_base()

SessionLocal=sessionmaker(bind=engine)



