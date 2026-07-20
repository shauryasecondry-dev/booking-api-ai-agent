from memory.hospital_state import HospitalState


def intake_node(state: HospitalState) -> HospitalState:
    """
    First node of the graph.

    Keeps conversation memory while resetting
    only workflow-related fields.
    """

    print("\n========== INTAKE NODE ==========\n")

    query = state.get("query", "").strip()

    history = state.get("history", [])

    history.append(f"User: {query}")

    state["history"] = history

    # ---------------------------------------
    # Reset ONLY workflow fields
    # ---------------------------------------

    state["intent"] = ""

    state["reasoning"] = ""

    state["response"] = ""

    state["tool_used"] = ""

    state["status"] = "Pending"

    state["resolved"] = False

    state["resolver_message"] = ""

    print("User Query :", query)

    print("State initialized successfully.")

    return state