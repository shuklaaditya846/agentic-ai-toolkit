from fastapi import APIRouter, HTTPException
from services.ollama_client import OllamaClient
from tools.llm_chat import LLMChat

router = APIRouter()

@router.get("/models")
async def fetch_models():
    try:
        ollama_client = OllamaClient()
        models = ollama_client.get_all_models()
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/models/start/{model_name}")
async def run_model(model_name: str):
    try:
        ollama_client = OllamaClient()
        result = ollama_client.start_model(model_name)
        return {"message": f"Model {model_name} started successfully.", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat")
async def chat_with_llm(model: str, message: str):
    try:
        llm_chat = LLMChat(model=model)
        response = llm_chat.chat_with_tools(message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))