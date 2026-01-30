import json
from langchain_groq import ChatGroq
from app.models.interaction import InteractionForm

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0
)

SYSTEM_PROMPT = """
You are an information extraction system.

Extract structured data from the user paragraph.
Return ONLY valid JSON.
Do not explain.
Do not add extra text.
If something is missing, return null.

Fields:
hcp_name
interaction_type
date (YYYY-MM-DD)
time (HH:MM)
sentiment
topics_discussed (array)
summary
materials_shared (array)
samples_distributed (true/false)
"""

def extract_interaction(text: str) -> InteractionForm:
    response = llm.invoke([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": text}
    ])

    data = json.loads(response.content)
    return InteractionForm(**data)
import re
from datetime import datetime

def extract_interaction(state):
    text = state["input"]

    form = {
        "hcp_name": None,
        "date": None,
        "sentiment": "Neutral",
        "brochures_shared": False,
        "interaction_type": "Discussion"
    }

    # Name detection
    name_match = re.search(r"(Dr\.?\s+[A-Z][a-z]+)", text)
    if name_match:
        form["hcp_name"] = name_match.group(1)

    # Date detection
    date_match = re.search(r"(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})", text)
    if date_match:
        try:
            form["date"] = str(datetime.strptime(date_match.group(1), "%d/%m/%Y").date())
        except:
            form["date"] = str(datetime.today().date())
    else:
        form["date"] = str(datetime.today().date())

    # Sentiment
    if any(w in text.lower() for w in ["happy", "positive", "good", "satisfied"]):
        form["sentiment"] = "Positive"
    elif any(w in text.lower() for w in ["angry", "negative", "bad", "unsatisfied"]):
        form["sentiment"] = "Negative"

    # Materials
    if any(w in text.lower() for w in ["brochure", "leaflet", "pamphlet"]):
        form["brochures_shared"] = True

    state["form"] = form
    return state
