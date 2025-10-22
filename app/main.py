from fastapi import FastAPI, Request, HTTPException
from app.agents.weather_agent import agent
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from app.agents.todo_list_agent import agent_executor


class WeatherRequest(BaseModel):
    location: str

class TodoRequest(BaseModel):
    message: str

class TodoResponse(BaseModel):
    response: str

app = FastAPI(
    title='weather agent',
    description="Realtime weather agent with analytics",
    version='0.1.0',
    debug=True
)


@app.get('/')
async def root():
    return {
        "message": "Welcome to weather agent",
        "version": '0.1.0',
    }


@app.post("/weather")
async def get_weather_info(req: WeatherRequest):
    query = f"What is the weather in {req.location}?"
    result = agent.run(query)
    return {"response": result}

@app.post("/chat-todo")
async def chat_todo(request: TodoRequest):
    try:
        user_input = request.message
        print('check user inpt :: ', user_input)
        response = agent_executor.invoke({"input": user_input})
        return JSONResponse(content={"response": response["output"]})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))