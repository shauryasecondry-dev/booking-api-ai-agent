from loaders.data_loader import DataLoader

from graph.resolver_node import ResolverNode
from graph.tool_router_node import ToolRouter
from graph.hospital_graph import HospitalGraph


loader = DataLoader()
loader.load_all_data()

resolver = ResolverNode(loader)
router = ToolRouter(loader)

hospital_graph = HospitalGraph(
    resolver,
    router
)

state = {

    "patient_id": "",

    "patient_name": "",

    "age": 22,

    "gender": "Male",

    "query": "Book appointment with Dr. Aditi Sharma tomorrow at 8 PM.",

    "intent": "",

    "symptoms": [],

    "disease": "",

    "medicine": "",

    "appointment_id": "",

    "appointment_date": "",

    "appointment_time": "",

    "doctor_id": "",

    "doctor_name": "",

    "emergency": False,

    "pregnant": False,

    "resolved": False,

    "resolver_message": "",

    "reasoning": "",

    "response": "",

    "history": [],

    "tool_used": "",

    "status": ""
}

state = hospital_graph.invoke(state)

print("\n========== FINAL RESPONSE ==========\n")

print("\n========== AI ==========\n")

print(state["response"])