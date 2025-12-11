from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: date
    

tasks: List[Task] = []

app = FastAPI()

@app.get('/task')
def get_all() -> List[Task]:
    return tasks

@app.get('/task/{id}')
def get_by_id(id: int) -> Task | dict:
    try:
      task = list(filter(lambda x: x.id == id, tasks))
      if task:
        return task[0]      
      else:
        return {'status': 'not found'}  
    except:
        return {'status': 'error'}

@app.post('/task')
def create(task: Task) -> Task | dict:
    try:
        task.id = len(tasks) + 1
        tasks.append(task)
        return task
    except:
        return {'status': 'error'}
    
@app.put('/task')
def update(task: Task) -> dict:
    try:
        for i, _task in enumerate(tasks):
            if _task.id == task.id:
                tasks[i] = task
                break
        return {'status': 'success'}
    except:
        return {'status': 'error'}
    
@app.delete('/task/{id}')
def delete(id: int) -> dict:
    global tasks
    try:
        temp_tasks = list(filter(lambda x: x.id == id, tasks))
        if temp_tasks:
            task = temp_tasks[0]
            tasks.remove(task)
            return {'status': 'success'}
        else:
            return {'status': 'fail'} 
    except:
        return {'status': 'error'}