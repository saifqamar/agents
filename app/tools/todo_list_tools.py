import os
import json
from typing import List, Dict, Optional
from datetime import datetime
from langchain.tools import tool

File_path = 'app/data/todo_list.json'

def load_todo_list():
    print('its here')
    if not os.path.exists(File_path):
        return []
    try:
        with open(File_path, 'r') as file:
            todo_list = json.load(file)
            return todo_list
    except json.JSONDecodeError:
        return []

def save_todo_list(todo_list):
    with open(File_path, 'w') as file:
        json.dump(todo_list, file, indent=4)
    

@tool(description='Add a new todo item to the list. Returns confirmation message or error if todo not found.')
def add_todo_item(item):
    todos = load_todo_list()
    new_id = len(todos) + 1
    todo_item = {
        "id": new_id,
        "item": item,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    todos.append(todo_item)
    save_todo_list(todos)
    return f"Todo added with ID {new_id}: {item}"

@tool(description='List all todos from the list. Returns formatted list of todos')
def get_todo_list():
    return load_todo_list()

@tool(description='Delete a todo permanently from the list using its ID number. Returns confirmation message or error if todo not found.')
def remove_todo_item(item_id):
    todos = load_todo_list()
    for i, todo in enumerate(todos):
        if todo['id'] == item_id:
            title = todo['item']
            todos.pop(i)
            save_todo_list(todos)
            return f"Todo ID {item_id} deleted: {title}"
        
    return f"Todo ID {item_id} not found."

@tool(description='Mark a specific todo as completed using its ID number. Returns confirmation message or error if todo not found.')
def Complete_todo(todo_id):
    todos = load_todo_list()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = True
            save_todo_list(todos)
            return f"Todo ID {todo_id} marked as completed."
    return f"Todo ID {todo_id} not found."

@tool(description='Update the task description of an existing todo using its ID number. Provide the new task text. Returns confirmation message or error if todo not found.')
def update_todo_item(todo_id, new_item):
    todos = load_todo_list()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['item'] = new_item
            save_todo_list(todos)
            return f"Todo ID {todo_id} updated to: {new_item}"
    return f"Todo ID {todo_id} not found."


tools = [
    add_todo_item,
    get_todo_list,
    remove_todo_item,
    Complete_todo,
    update_todo_item
]