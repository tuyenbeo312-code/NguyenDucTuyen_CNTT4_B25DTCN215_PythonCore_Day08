from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Numeric
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from pydantic import BaseModel

# Bài 1
DATA_URL = "mysql+pymysql://root:tuyen111273@localhost:3306/library_db"
engine = create_engine(DATA_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class BookModel(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(50), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    price = Column(Numeric(10, 2), nullable=False, default=0)
    pages = Column(Integer, nullable=False, default=0)


Base.metadata.create_all(bind=engine)

#  Bài 2
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class BookCreate(BaseModel):
    code: str
    title: str
    price: float
    pages: int


@app.post("/books", status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = BookModel(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@app.get("/books", status_code=200)
def get_books(db: Session = Depends(get_db)):
    return db.query(BookModel).all()
