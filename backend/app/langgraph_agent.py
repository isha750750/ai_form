from langgraph.graph import StateGraph
from langchain_groq import ChatGroq

llm = ChatGroq(
    api_key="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",
    model="gemma2-9b-it"
)

def log_interaction(state):
    text = state["message"]

    prompt = f"""
    From the text below extract:
    - HCP Name
    - Date (today if not mentioned)
    - Time (if mentioned)
    - Sentiment (positive/negative/neutral)
    - Materials shared (brochure, samples, slides, etc.)
    - Short summary

    Return ONLY valid JSON with keys:
    hcp_name, interaction_date, interaction_time, sentiment, materials_shared, summary

    TEXT:
    {text}
    """

    result = llm.invoke(prompt)
    state["form"] = eval(result.content)
    return state

def edit_interaction(state):
    correction = state["message"]
    existing = state["form"]

    prompt = f"""
    Update ONLY the incorrect fields based on:
    {correction}

    Existing data:
    {existing}

    Return updated JSON only.
    """
    result = llm.invoke(prompt)
    state["form"] = eval(result.content)
    return state

def clear_form(state):
    state["form"] = {}
    return state

def summarize_interaction(state):
    prompt = f"Summarize this interaction: {state['form']}"
    result = llm.invoke(prompt)
    state["form"]["summary"] = result.content
    return state

def mark_materials(state):
    if "sample" in state["message"].lower():
        state["form"].setdefault("materials_shared", []).append("Sample")
    return state

graph = StateGraph(dict)
graph.add_node("log", log_interaction)
graph.add_node("edit", edit_interaction)
graph.add_node("clear", clear_form)
graph.add_node("summary", summarize_interaction)
graph.add_node("materials", mark_materials)

graph.set_entry_point("log")
graph.compile()
