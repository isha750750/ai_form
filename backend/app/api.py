from fastapi import APIRouter
from app.schemas import ChatRequest
from app.langgraph_agent import graph

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    result = graph.invoke({
        "message": req.message,
        "form": {}
    })
    return result["form"]
