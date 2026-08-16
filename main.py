from fastapi import FastAPI
from pydantic import BaseModel

class todo(BaseModel):
    id:int
    title:str


todos=[]
app=FastAPI()

@app.post('/todos')
def create_todo(Todo:todo):
    todos.append(Todo)
    return{
        "data":todos
    }

@app.get('/todos')
def get_todos():
    return todos


@app.get('/todo')
def get_todo(todo_id:int ):
    for todo in todos:
        if todo.id==todo_id:           
            return todo
    return{"err":"no todo presnt "}

@app.put('/todos/{todo_id}')
def update_todo(todo_id:int,updated_todo:todo):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return{
                "message":"data updated",
                'data':updated_todo
            }
    return {
        'error':'no todo is presnet'
    }    
@app.delete('/todos/{todo_id}')
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo==todo_id:
            todos.pop(index)
            return {'message':'data deleted'}
    return {'error':'todo IS  not found  '}