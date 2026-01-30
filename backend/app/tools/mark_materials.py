def mark_materials(state):
    if "brochure" in state["input"].lower():
        state["form"]["brochures_shared"] = True
    return state
