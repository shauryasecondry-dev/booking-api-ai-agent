import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from memory.hospital_state import HospitalState

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# -------------------------------------------------------
# Guardrail Keywords
# -------------------------------------------------------

EMERGENCY_KEYWORDS = [
    "chest pain",
    "heart attack",
    "stroke",
    "can't breathe",
    "difficulty breathing",
    "heavy bleeding",
    "unconscious",
    "seizure",
    "cardiac arrest",
    "anaphylaxis"
]

PREGNANCY_KEYWORDS = [
    "pregnant",
    "pregnancy",
    "labour",
    "labor",
    "contractions"
]

# -------------------------------------------------------
# System Prompt
# -------------------------------------------------------

PLANNER_PROMPT = """
You are the planner for a Hospital AI Assistant.

Your ONLY task is to classify the user's intent.

Return EXACTLY ONE of these words:

appointment
cancel
reschedule
availability
disease_lookup
medicine_lookup
prescription
reminder
emergency

Rules:

- Book, schedule or make an appointment -> appointment
- Cancel an appointment -> cancel
- Reschedule or change an appointment -> reschedule
- Ask which doctors are available -> availability
- Ask for medicine for a disease -> medicine_lookup
- Ask what medicine should be taken -> medicine_lookup
- Ask about symptoms or possible disease -> disease_lookup
- Ask for prescriptions -> prescription
- Ask for reminders -> reminder
- Emergency symptoms -> emergency

Return ONLY one word.

Do not explain.
"""


def planner_node(state: HospitalState) -> HospitalState:

    print("\n========== PLANNER NODE ==========\n")

    query = state["query"].lower()

    # ----------------------------------------
    # Emergency Guardrails
    # ----------------------------------------

    if any(word in query for word in EMERGENCY_KEYWORDS):

        state["intent"] = "emergency"
        state["reasoning"] = "Emergency keyword detected."
        state["tool_used"] = "Emergency Tool"

        return state

    if any(word in query for word in PREGNANCY_KEYWORDS):

        state["intent"] = "emergency"
        state["pregnant"] = True
        state["reasoning"] = "Pregnancy override activated."
        state["tool_used"] = "Emergency Tool"

        return state

    # ----------------------------------------
    # Ask LLM
    # ----------------------------------------

    response = llm.invoke(
        [
            SystemMessage(content=PLANNER_PROMPT),
            HumanMessage(content=query)
        ]
    )

    intent = response.content.strip().lower()

    valid_intents = [
        "appointment",
        "cancel",
        "reschedule",
        "availability",
        "disease_lookup",
        "medicine_lookup",
        "prescription",
        "reminder",
        "emergency"
    ]

    if intent not in valid_intents:
        intent = "disease_lookup"

    state["intent"] = intent
    state["reasoning"] = f"LLM classified intent as '{intent}'."

    print("Intent :", intent)

    return state