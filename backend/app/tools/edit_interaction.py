def edit_interaction(state):
    correction = state["input"]
    updated = llm.invoke(
        f"Update only incorrect fields: {correction} using {state['form']}"
    )
    state["form"] = updated.content
    return state
