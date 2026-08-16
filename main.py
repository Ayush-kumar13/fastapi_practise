from fastapi import FastAPI
from pydantic import BaseModel

class loginDetails(BaseModel):
    name:str
    userid:int
    password:str
class details(BaseModel):
    name:str
    userid:int


app=FastAPI()

@app.get('/user', response_model=details)
def get_user():
    return {
        # yha details wla system ay 
        # class asme honi chahaea exact whi scema nhi to intenal error aega 
        'name':'raju',
        'userid':1234
    }
