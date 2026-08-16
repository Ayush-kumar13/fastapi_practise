from fastapi import FastAPI
from pydantic import BaseModel

user={}


app=FastAPI()
class address(BaseModel):
    district:str
    zipcode:int
    area:str
    state:str
class basic_info(BaseModel):
    name:str
    id:int
    location:address
    gender:str



@app.post('/details')
def create_info(data:basic_info):
    user.append(data)
    return {
        'Deatails':user
    }   
@app.get('/details')
def get_data():
    return{
        'data':user
    }