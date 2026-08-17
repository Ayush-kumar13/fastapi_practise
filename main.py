from fastapi import FastAPI , HTTPException, Depends , Header

app=FastAPI()

def verify_token(token:str=Header(None)):
    if token!="mytoken":
        raise HTTPException (
            status_code=401,
            detail='unautorized'
        )
    return{
        'user':'authorized user'
    }

@app.get('/user')
def get(users=Depends(verify_token)):
    return {
        'message':'secure data',
        'user':users
    }