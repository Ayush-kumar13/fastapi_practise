from fastapi import Depends, FastAPI
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

app = FastAPI()

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home(db: Session = Depends(get_db)):
    return {"message": "db connected fine"}


# engine = database connection setup
# SessionLocal = database session banata hai
# Depends(get_db) = FastAPI automatically database session provide karta hai


# FastAPI
#    ↓
# / GET request
#    ↓
# home()
#    ↓
# Depends(get_db)
#    ↓
# SessionLocal()
#    ↓
# Database session
#    ↓
# db
#    ↓
# home() uses db
#    ↓
# db.close()



# 1 Ye sab database ke saath kaam karne ke liye hain.

# Simple meaning:

# * Column → database table ka column
# * Integer → number wala data
# * String → text wala data
# * create_engine → database se connection banata hai
# * Session → database se baat karne ke liye
# * declarative_base → table ka model/class banane ke liye
# * sessionmaker → database sessions banane ke liye

