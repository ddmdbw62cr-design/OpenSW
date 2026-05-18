from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

sessionLocal = sessionmaker(bind=engine)
Base= declarative_base()

from sqlalchemy import Column, Integer, String

class UserDB(Base):
    __tablename__="users"

    id=Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String)
    age = Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()