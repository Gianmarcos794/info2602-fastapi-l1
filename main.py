from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
async def hello_world():
    return 'Hello, World!'

### New Function
@app.get('/data.json/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student
    
@app.get("/stats")
async def get_stats():
    stats = {}

    for student in data:
        meal = student["meal"]
        programme = student["programme"]

        stats[meal] = stats.get(meal, 0) + 1
        stats[programme] = stats.get(programme, 0) + 1

    return stats
  
  
@app.get("/add/{a}/{b}")
async def add(a: float, b: float):
    return a + b


@app.get("/subtract/{a}/{b}")
async def subtract(a: float, b: float):
    return a - b


@app.get("/multiply/{a}/{b}")
async def multiply(a: float, b: float):
    return a * b


@app.get("/divide/{a}/{b}")
async def divide(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return a / b
      