def summarize_interaction(state):
    summary = llm.invoke(f"Summarize: {state['form']}")
    state["summary"] = summary.content
    return state
