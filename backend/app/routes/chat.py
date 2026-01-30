from fastapi import APIRouter, HTTPException
from app.tools.extract_interaction import extract_interaction

router = APIRouter()

@router.post("/chat")
def chat(payload: dict):
    try:
        text = payload.get("input", "")
        form = extract_interaction(text)
        return {"form": form.dict()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
