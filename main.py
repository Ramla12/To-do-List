#run using uvicorn main:api --reload
#run using fastapi dev main.py

from fastapi import FastAPI

#Simulates a database that we'll use HTTP methods to access and change
all_todos =[
    {'todo_id': 1, 'todo_name': 'Sports', 'todo_description': 'Got to the gym'},
    {'todo_id': 2, 'todo_name': 'Read', 'todo_description': 'Read 10 pages'},
    {'todo_id': 3, 'todo_name': 'Shop', 'todo_description': 'Go shopping'},
    {'todo_id': 4, 'todo_name': 'Study', 'todo_description': 'Study for exam'},
    {'todo_id': 5, 'todo_name': 'Meditate', 'todo_description': 'Meditate for 10 minutes'}
]
api = FastAPI()

@api.get('/')
def begin():
    return {'message': 'Hello World'}

#function to get a specific item from the todo list 
#path parameter: have to pass the information in the path

@api.get('/todos/{todo_id}') #todo_id can now be used as an input for a function
def get_todo(todo_id):  #if this were a database, we would use async
    for todo in all_todos:
        if todo['todo_id'] == todo_id:
            return {'result': todo }


#function to get all the items from a todo list. Utilizes a query parameter that allows users to specify up to a certain number
@api.get('/todos')
def get_todos(first_n:int = None):  #initializes first_n to none, and because it's not specified in the path it is a query
    if first_n:
        return all_todos[:first_n]
    else:
        return all_todos

#create a new to_do task and add it to the list
@api.post('/todos')
def create_todo(todo:dict):
    new_todo_id = max(todo['todo_id'] for todo in all_todos) + 1
    new_todo = {
        'todo_id': new_todo_id,
        'todo_name': todo['todo_name'],
        'todo_description': todo['todo_description']
    }
    all_todos.append(new_todo)
    return new_todo

#update a todo task in the dictionary
@api.put('/todos/{todo_id}')
def update_todo(todo_id: int,  updated_todo: dict):
    for todo in all_todos:
        if todo['todo_id']== todo_id:
            todo['todo_name'] = updated_todo['todo_name']
            todo['todo_description']= updated_todo['todo_description']
            return todo
    return "Error not found" #if we cant find a matching todo_id 

#delete method
@api.delete('/todos/{todo_id}')
def delete(todo_id: int):
    for index, todo in enumerate(all_todos):
        if todo['todo_id']==todo_id:
            deleted_todo = all_todos.pop(index)
            return deleted_todo
    return 'Error not found'