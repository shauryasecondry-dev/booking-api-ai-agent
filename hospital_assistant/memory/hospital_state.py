from typing import TypedDict, List


class HospitalState(TypedDict):
    """
    Shared memory used by the Hospital AI Assistant.

    Every LangGraph node receives this state,
    updates it, and passes it to the next node.
    """

    # =====================================================
    # Patient Information
    # =====================================================

    patient_id: str
    patient_name: str
    age: int
    gender: str

    # =====================================================
    # User Query
    # =====================================================

    query: str
    intent: str

    # =====================================================
    # Medical Information
    # =====================================================

    symptoms: List[str]
    disease: str
    medicine: str

    # =====================================================
    # Appointment Information
    # =====================================================

    appointment_id: str
    appointment_date: str
    appointment_time: str

    # =====================================================
    # Doctor Information
    # =====================================================

    doctor_id: str
    doctor_name: str

    # =====================================================
    # Emergency Information
    # =====================================================

    emergency: bool
    pregnant: bool

    # =====================================================
    # AI Reasoning
    # =====================================================

    reasoning: str

    # =====================================================
    # Response
    # =====================================================

    response: str

    # =====================================================
    # Conversation Memory
    # =====================================================

    history: List[str]

    # =====================================================
    # Workflow Tracking
    # =====================================================

    tool_used: str
    status: str