from fastapi import APIRouter, Depends, HTTPException
from app.models.schemas import ChatRequest, TemplateRequest
from app.services.auth_service import verify_token # You need to rename auth.py to services/auth_service.py
from app.services.llm_engine import process_chat_request, llm_pro
from app.core.queue import ai_queue
from langchain_core.messages import SystemMessage, HumanMessage
from app.prompts import BASE_PROMPT
from app.defaults.node import base_prompt as node_base_prompt
from app.defaults.react import base_prompt as react_base_prompt

router = APIRouter()

@router.post("/chat")
async def chat_route(req: ChatRequest, user_id: int = Depends(verify_token)):
    try:
        # USE THE QUEUE HERE
        response = await ai_queue.run_in_queue(process_chat_request, req.messages)
        return {"response": response}
    except Exception as e:
        print(f"Error in /chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/template")
async def template_route(req: TemplateRequest):
    try:
        system_instruction = "Return either node or react based on what you think this project should be. Only return a single word."
        
        # We can also queue this if we want, though it's lighter
        response = await ai_queue.run_in_queue(
            llm_pro.ainvoke, 
            [SystemMessage(content=system_instruction), HumanMessage(content=req.prompt)]
        )
        
        answer = response.content.strip().lower()
        
        # ... logic for returning prompts (same as before) ...
        # (Shortened for brevity, paste your logic here)
        if answer == "react":
             return {"prompts": [BASE_PROMPT, react_base_prompt], "uiPrompts": [react_base_prompt]}
        return {"prompts": [node_base_prompt], "uiPrompts": [node_base_prompt]}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))