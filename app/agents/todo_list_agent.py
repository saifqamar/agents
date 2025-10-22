from langchain.agents import initialize_agent, Tool, AgentType, AgentExecutor, create_tool_calling_agent
from app.tools.todo_list_tools import tools
from app.langchain_config import get_chat_model
from app.prompt_templates import todo_prompt

llm = get_chat_model()

print("Tools loaded for todo agent: ", tools)
print('Prompt template for todo agent: ', todo_prompt)
agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=todo_prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    return_intermediate_steps=True,
    handle_parsing_errors=True,
)
