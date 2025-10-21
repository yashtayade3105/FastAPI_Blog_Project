from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas, models
from .database import engine, get_db
from sqlalchemy.orm import Session
# from typing import List
from .routers import blog, user, authentication
# from . import hashing
# from passlib.context import CryptContext


app = FastAPI()

# this below line is extremely important beacuse this line is actually going to create the table into your database
models.Base.metadata.create_all(engine)

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

# # type1 : 
# @app.post('/hello')
# def create(title, body):
#     return {'title : ': title, 'body : ': body}
#     # return 'creating blog'


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close


# @app.post('/blog',status_code = status.HTTP_201_CREATED, tags=["BLOGS"])
# def create(request : schemas.Blog, db : Session=Depends(get_db),):
#     new_blog = models.Blog(title=request.title, body=request.body, user_id=1)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog

# @app.delete('/blog/{id}', status_code=status.HTTP_204_NO_CONTENT, tags=["BLOGS"])
# def destroy_blog(id, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id)

#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} is not found")
#     blog.delete(synchronize_session=False)
#     db.commit()
#     return {'Done'}




# @app.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED, tags=["BLOGS"])
# def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id)
#     if not blog.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} is not found"
#         )
    
#     # Convert Pydantic model to dict before updating
#     blog.update(request.dict(exclude_unset=True))
#     db.commit()
#     return {"detail": "updated"}


# @app.get('/blog', response_model=List[schemas.ShowBlog], tags=["BLOGS"])
# def all(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs


# @app.get('/blog/{id}', status_code=200, response_model=schemas.ShowBlog, tags=["BLOGS"])
# def show(id, response : Response, db:Session = Depends(get_db)):
#     blog_var = db.query(models.Blog).filter(models.Blog.id == id).first()
#     if not blog_var:
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {'detail' : f"blog with the {id} is not available."}

#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"blog with the {id} is not available.")

#     return blog_var         


# for password hashing 
# pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated ="auto")


# @app.post('/user', response_model=schemas.ShowBlog, tags=["USERS"])
# def create_user(request : schemas.User, db : Session = Depends(get_db)):
#     # for hashing the password
#     # hashedPassword = pwd_cxt.hash(request.password)
#     new_user = models.User(name=request.name, email=request.email, password = request.password)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @app.get('/user/{id}', response_model=schemas.ShowUser,tags=["USERS"])
# def get_user(id:int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id).first()

#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"User with the id {id} is not available.")
    
#     return user


    
    