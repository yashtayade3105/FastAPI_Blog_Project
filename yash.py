from fastapi import FastAPI
# Optional is present in typing module we need to import it for usinng optional query parameters
from typing import Optional
# the base model should be pydantic so we need to import it form pydantic
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# Conncept 1: Basic Routing in FastAPI *******************************************************

# basic 1
# @app.get('/')
# def demo():
#     """we can I am actually creatinng a simple string response"""
#     return "Hello, Yash How Are You?"

# basic 2
# @app.get('/')
# def index():
#     return {"data" : {'name' : 'Yash'}}


# @app.get('/about')
# def about():
#     return {'data' : 'This is an about page'}


# COncept 2: App name, file_name, function name doesn't matter*************************************

# example : 
# myapp = FastAPI()

# @myapp.get('/')
# def demo_home():
#     return {"message" : "This is an Home Page OF our App"}

# @myapp.get('/info')
# def demo_info_yash():
#     return {"message" : "This is an Info Page Of our App"}

# Concept 3 : Path Parameter in FastAPI along with data validation using pydantic*******************************

# VERSION 1
# @app.get('/')
# def index():
#     return {'data' : 'Blog list'}

# @app.get('/blog/{id}')
# def show(id : int):
#     return {'data' : id}

# @app.get('/blog/unpublished')
# def unpublished():
#     return {'data' : 'All unpublished blogs'}

# @app.get('/blog/{id}/comments')
# def comments(id):

#     return {'data' : {'1', '2'}}


# VERSION 2
"""In version gives an error because FastAPI read the code line by line and when it reaches to blog/{id} 
it assumes that unpublished is an id and throws an error because it cannot convert unpublished to int."""

# @app.get('/')
# def index():
#     return {'data' : 'Blog List'}

# @app.get('/blog/unpublished')
# def unpublished():
#     return {'data' : 'All Unpublished Blogs'}

# @app.get('/blog/{id}')
# def show(id : int):
#     return {'data' : id}

# @app.get('/blog/{id}/comments')
# def comments(id):
#     return {'data ' : {'1' , '2'}}


# Concept 4 : Query Parameters in FastAPI***********************************************************************


# type 1
# @app.get('/blog')
# def index(limit=10):
#     return {'data' : f'{limit} Blogs from the DB'}

# type 2
# @app.get('/blog')
# def index(limit : int=10, published : bool=True):
#     # only get 10 published blogs
#     # return published

#     if published:
#         return {'data' : f'{limit} Published Blogs from the DB'}
#     else:
#         return {'data' : f'{limit} Blogs from the DB'}

# # type 3 
# """Sort is an optional parameter"""

# @app.get('/blog')
# def index(limit : int=10, published : bool=True, sort : Optional[str]=None):
   
#     # return published

#     if published:
#         return {'data' : f'{limit} Published Blogs from the DB'}
#     else:
#         return {'data' : f'{limit} Blogs from the DB'}


# @app.get('/blog/unpublished')
# def unpublished():
#     return {'data' : 'All Unpublished Blogs'}

# @app.get('/blog/{id}')
# def show(id : int):
#     return {'data' : id}

# @app.get('/blog/{id}/comments')
# def comments(id, limit : int=10):
#     return limit
#     return {'data ' : {'1' , '2'}}


# Conept 5 : Request Body in FastAPI***********************************************************************


@app.get('/blog')
def index(limit : int=10, published : bool=True, sort : Optional[str]=None):
   
    # return published

    if published:
        return {'data' : f'{limit} Published Blogs from the DB'}
    else:
        return {'data' : f'{limit} Blogs from the DB'}


@app.get('/blog/unpublished')
def unpublished():
    return {'data' : 'All Unpublished Blogs'}

@app.get('/blog/{id}')
def show(id : int):
    return {'data' : id}

@app.get('/blog/{id}/comments')
def comments(id, limit : int=10):
    return limit
    return {'data ' : {'1' , '2'}}


class Blog(BaseModel):
    # pass
    title : str
    body : str
    published : Optional[bool]


@app.post('/blog')
def create_blog(blog : Blog):
    # return request
    # return {'data' : f'Blog is created with title as {request.title} and body as {request.body}'}
    return {'data' : f'Blog is created with title as {blog.title} and body as {blog.body}'}

# Concept 6 : If you wont to change the port your are ablle to change the port in FastAPI***********************************************************************

# it is only for debugging purpose

# if __name__ == '__main__':
#     uvicorn.run(app, host='127.0.0.1', port=3103)

# Concept 7 : Pydantic Schema And Perform some crud peration using pydantic model***********************************************************************
