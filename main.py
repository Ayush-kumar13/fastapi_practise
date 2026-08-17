from fastapi import FastAPI , HTTPException, Depends , Header ,Request
import time
app=FastAPI()

@app.middleware('http')
async def log_middleware(request:Request,call_next):
    start_time=time.time()
    response=await call_next(request)
    prossesing_time=time.time()-start_time
    print(f"path:{request.url.path}| time :{prossesing_time}")
    return response

# second middle ware  example 

@app.middleware('http')
async def my_middleware(request:Request,call_next):
    print('request recieved')
    response=await call_next(request)
    print('response sent')
    return response