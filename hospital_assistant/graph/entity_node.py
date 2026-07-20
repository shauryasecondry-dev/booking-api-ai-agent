import json
import re

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from memory.hospital_state import HospitalState


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


ENTITY_PROMPT = """
You are an entity extraction system for a hospital AI assistant.

Extract ONLY information explicitly mentioned by the user.

DO NOT GUESS.

DO NOT INVENT doctors, diseases, medicines, dates, symptoms or patient IDs.

If something is not mentioned,
return an empty string.

IDs that look like a letter followed by digits (e.g. "A001", "A012") are
appointment IDs, not patient IDs. Patient IDs look like "P001", "P002" etc.
Put appointment-style IDs in "appointment_id", not "patient_id".

Return ONLY valid JSON.

{
    "patient_id":"",
    "doctor_name":"",
    "appointment_id":"",
    "appointment_date":"",
    "appointment_time":"",
    "medicine":"",
    "disease":"",
    "symptoms":[]
}
"""


def entity_node(state: HospitalState) -> HospitalState:

    print("\n========== ENTITY EXTRACTION ==========\n")

    response = llm.invoke([
        SystemMessage(content=ENTITY_PROMPT),
        HumanMessage(content=state["query"])
    ])

    raw = response.content.strip()

    # ---------------------------------------
    # Remove Markdown
    # ---------------------------------------

    raw = re.sub(r"^```json\s*", "", raw)
    raw = re.sub(r"^```", "", raw)
    raw = re.sub(r"```$", "", raw)
    raw = raw.strip()

    try:

        data = json.loads(raw)

    except Exception as e:

        print("\nJSON Parse Error")
        print(e)
        print(raw)

        return state

    # ====================================================
    # Preserve Existing Memory
    # Only overwrite if LLM extracted something
    # ====================================================

    if data.get("patient_id"):
        state["patient_id"] = data["patient_id"]

    if data.get("doctor_name"):
        state["doctor_name"] = data["doctor_name"]

    if data.get("appointment_id"):
        state["appointment_id"] = data["appointment_id"]

    if data.get("appointment_date"):
        state["appointment_date"] = data["appointment_date"]

    if data.get("appointment_time"):
        state["appointment_time"] = data["appointment_time"]

    if data.get("medicine"):
        state["medicine"] = data["medicine"]

    if data.get("disease"):
        state["disease"] = data["disease"]

    if data.get("symptoms"):
        state["symptoms"] = data["symptoms"]

    print("\n===== EXTRACTED ENTITIES =====")
    print(data)

    return state