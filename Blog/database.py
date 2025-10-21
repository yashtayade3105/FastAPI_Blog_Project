from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# it is for sqlite database
# SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

# for postgresql database 
SQLALCHEMY_DATABASE_URL = "postgresql://blog_web_ezr9_user:98WltS2oAc4dtIHhcYwCz9wquUhehzew@dpg-d3ridnk9c44c73anbrn0-a.oregon-postgres.render.com/blog_web_ezr9"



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