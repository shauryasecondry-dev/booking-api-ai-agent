from loaders.data_loader import DataLoader

from graph.resolver_node import ResolverNode
from graph.tool_router_node import ToolRouter
from graph.hospital_graph import HospitalGraph

from memory.conversation_memory import ConversationMemory


# =====================================================
# Load Database
# =====================================================

loader = DataLoader()
loader.load_all_data()

resolver = ResolverNode(loader)

router = ToolRouter(loader)

hospital_graph = HospitalGraph(
    resolver,
    router
)

# =====================================================
# Conversation Memory
# =====================================================

memory = ConversationMemory()

# =====================================================
# Hospital AI
# =====================================================

print("\n========================================")
print("      HOSPITAL AI ASSISTANT")
print("========================================")
print("Type 'exit' anytime to quit.\n")

while True:

    query = input("You : ").strip()

    if query.lower() == "exit":

        print("\nGoodbye!\n")
        break

    # =================================================
    # Initial State
    # =================================================

    state = {

        "patient_id": memory.last_patient_id,

        "patient_name": memory.last_patient_name,

        "age": 22,

        "gender": "Male",

        "query": query,

        "intent": "",

        "symptoms": [],

        "disease": memory.last_disease,

        "medicine": memory.last_medicine,

        "appointment_id": memory.last_appointment_id,

        "appointment_date": "",

        "appointment_time": "",

        "doctor_id": memory.last_doctor_id,

        "doctor_name": memory.last_doctor_name,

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

    # =================================================
    # Run Graph
    # =================================================

    state = hospital_graph.invoke(state)
    

    # =================================================
    # Update Conversation Memory
    # =================================================

    if state["patient_id"]:
        memory.last_patient_id = state["patient_id"]

    if state["patient_name"]:
        memory.last_patient_name = state["patient_name"]

    if state["doctor_id"]:
        memory.last_doctor_id = state["doctor_id"]

    if state["doctor_name"]:
        memory.last_doctor_name = state["doctor_name"]

    if state["appointment_id"]:
        memory.last_appointment_id = state["appointment_id"]
        

    if state["disease"]:
        memory.last_disease = state["disease"]

    if state["medicine"]:
        memory.last_medicine = state["medicine"]

    if state["symptoms"]:
        memory.last_symptoms = state["symptoms"]

    # =================================================
    # Display Response
    # =================================================

    print("\n")
    print(state["response"])
    print("\n")