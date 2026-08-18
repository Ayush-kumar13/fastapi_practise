from fastapi import FastAPI ,Depends
from sqlalchemy import Column ,Integer,String,create_engine
from sqlalchemy.orm import declarative_base,Session,sessionmaker

app=FastAPI()

DATABASE_URL='sqlite:///./test.db'

engine=create_engine(
    DATABASE_URL,
    connect_args={
        'check_same_thread':False
    }
)
SessionLocal=sessionmaker(bind=engine)
Base=declarative_base()

class Todo(Base):
    __tablename__='todos'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    completed=Column(String)

    
Base.metadata.create_all(bind=engine)  
def get_db():
    db=SessionLocal()
    try :
        yield db
    finally:
        db.close()
 
@app.post('/todos')
def create_todo(title:str,db:Session=Depends(get_db)):
    todo=Todo(title=title,completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        'message':'todo created',
        'data':todo
    }