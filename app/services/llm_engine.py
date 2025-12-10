from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, BaseMessage
from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import List

from app.core.config import settings
from app.prompts import get_system_prompt

# Initialize Models
llm_flash = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=settings.GOOGLE_API_KEY,
    max_output_tokens=8000
)

llm_pro = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash", 
    google_api_key=settings.GOOGLE_API_KEY
)

# LangGraph State
class AgentState(BaseModel):
    messages: List[BaseMessage]

def call_model(state: AgentState):
    messages = state.messages
    response = llm_flash.invoke(messages)
    return {"messages": [response]}

# Build Graph
workflow = StateGraph(AgentState)
workflow.add_node("agent", call_model)
workflow.set_entry_point("agent")
workflow.add_edge("agent", END)
chat_app = workflow.compile()

async def process_chat_request(messages_data):
    """Business logic to process chat"""
    langchain_messages = [SystemMessage(content=get_system_prompt())]
    
    for m in messages_data:
        if m.role == "user":
            langchain_messages.append(HumanMessage(content=m.content))
        elif m.role == "assistant":
            langchain_messages.append(AIMessage(content=m.content))
    
    # Invoke LangGraph
    result = await chat_app.ainvoke({"messages": langchain_messages})
    return result["messages"][-1].content