
# app/tools/log_interaction.py

from langchain_groq import ChatGroq

llm = ChatGroq(
    api_key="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",
    model="gemma2-9b-it"
)
def log_interaction(state):
    prompt = state["input"]
    response = llm.invoke(
        f"Extract HCP name, date, sentiment, brochures shared from: {prompt}"
    )
    state["form"] = response.content
    return state
