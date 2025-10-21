from sqlalchemy.orm import Session
from fastapi import HTTPException,status

from .. import models, schemas




def get_all(db:Session):
    blogs = db.query(models.Blog).all()
    return blogs

def create(request: schemas.Blog, db:Session):
    new_blog = models.Blog(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(id:int, db:Session):
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)

    if not blog_query.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} is not found")
    blog_query.delete(synchronize_session=False)
    db.commit()
    return {'Done'}

def update(id : int, request : schemas.Blog, db : Session):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Blog with id {id} is not found"
        )
    
    # Convert Pydantic model to dict before updating
    blog.update(request.dict(exclude_unset=True))
    db.commit()
    return {"detail": "updated"}


def show(id:int, db:Session):
     blog_var = db.query(models.Blog).filter(models.Blog.id == id).first()
     if not blog_var:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail' : f"blog with the {id} is not available."}

        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"blog with the {id} is not available.")

     return blog_var   
