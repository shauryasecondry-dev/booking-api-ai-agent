from langgraph.graph import StateGraph, END

from memory.hospital_state import HospitalState

from graph.intake_node import intake_node
from graph.planner_node import planner_node
from graph.entity_node import entity_node
from graph.response_node import response_node


class HospitalGraph:

    def __init__(self, resolver, router):

        self.resolver = resolver
        self.router = router

        builder = StateGraph(HospitalState)

        # -----------------------------
        # Nodes
        # -----------------------------

        builder.add_node("intake", intake_node)

        builder.add_node("planner", planner_node)

        builder.add_node("entity", entity_node)

        builder.add_node("resolver", self.resolver.resolve)

        builder.add_node("tool_router", self.router.run)

        builder.add_node("response", response_node)

        # -----------------------------
        # Flow
        # -----------------------------

        builder.set_entry_point("intake")

        builder.add_edge("intake", "planner")

        builder.add_edge("planner", "entity")

        builder.add_edge("entity", "resolver")

        builder.add_edge("resolver", "tool_router")

        builder.add_edge("tool_router", "response")

        builder.add_edge("response", END)

        self.graph = builder.compile()

    def invoke(self, state):

        return self.graph.invoke(state)