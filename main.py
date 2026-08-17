from fastapi import FastAPI , HTTPException, Depends , Header ,Request
import sqlite3
app=FastAPI()
conn=sqlite3.connect('test.db',check_same_thread=False)
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMeRY KEY,
        title TEXT,
        Completed TEXT
)

""")
conn.commit()

@app.get('/')
def home():
    return{
        'mesage':'sqllite'
    }