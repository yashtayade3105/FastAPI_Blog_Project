from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# it is for sqlite database
# SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

# for postgresql database 
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:yash%403375@localhost:5432/blog_web"


# it is for sqlite database
# engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# now for postgrsql database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base = declarative_base()



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close