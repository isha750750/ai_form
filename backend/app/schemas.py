from pydantic import BaseModel
from typing import Optional
from datetime import date, time

class ChatRequest(BaseModel):
    message: str

class InteractionState(BaseModel):
    hcp_name: Optional[str] = None
    interaction_date: Optional[date] = None
    interaction_time: Optional[str] = None
    sentiment: Optional[str] = None
    materials_shared: Optional[list[str]] = []
    summary: Optional[str] = None
