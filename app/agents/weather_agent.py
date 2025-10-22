from langchain.agents import initialize_agent, Tool, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from app.tools.weather_tools import get_weather
from app.langchain_config import get_chat_model


llm = get_chat_model()

tools =[
    Tool(
        name="get_weather",
        func=get_weather,
        description="get the weather of city"
    )
]

agent = initialize_agent(
    tools= tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
