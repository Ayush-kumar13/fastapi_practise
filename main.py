from fastapi import FastAPI
from pydantic import BaseModel

class schema(BaseModel):
    name:str
    id:int

users=[]

app=FastAPI()

@app.post('/users')
def create_user(user:schema):
    users.append(user)
    return {
        'message ':'craeted'
        ,'data':user
    }

@app.put('/users/{user_id}')
def updated_user(user_id:int,user:schema , notify:bool=False):
    if user_id<len(users):
        users[user_id]=user
        return{
            'mesage':'user updated',
            'notify':notify,
            'data':user
        }
    return{
        'error':'user not found'
    }