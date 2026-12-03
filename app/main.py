import os
from fastapi import FastAPI,HTTPException,Depends,Header,APIRouter
from dotenv import load_dotenv
from sqlmodel import create_engine

load_dotenv()
app=FastAPI()
database=os.getenv("DatabaseURL")
engine=create_engine(database,echo=True)
@app.get("/health")
def healthCheck():
    return{
        "message":"Sys_Online"
    }