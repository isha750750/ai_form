from pydantic import BaseModel
from typing import Optional, List

class InteractionForm(BaseModel):
    hcp_name: Optional[str]
    interaction_type: Optional[str]
    date: Optional[str]
    time: Optional[str]
    sentiment: Optional[str]
    topics_discussed: Optional[List[str]]
    summary: Optional[str]
    materials_shared: Optional[List[str]]
    samples_distributed: Optional[bool]
