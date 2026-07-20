from datetime import datetime, timedelta

from memory.hospital_state import HospitalState


class ResolverNode:
    """
    Resolves entities extracted by the LLM into
    database-ready values and fills missing values
    using conversation memory.
    """

    def __init__(self, loader):
        self.loader = loader

    # =====================================================
    # Main Resolver
    # =====================================================

    def resolve(self, state: HospitalState):

        print("\n========== RESOLVER NODE ==========\n")

        state["resolved"] = True
        state["resolver_message"] = "Entities resolved successfully."

        # ----------------------------------------
        # Conversation Memory
        # ----------------------------------------

        self.resolve_from_memory(state)

        # ----------------------------------------
        # Resolve Doctor only when needed
        # ----------------------------------------

        if state["intent"] in ["appointment", "reschedule"]:
            self.resolve_doctor(state)

        # ----------------------------------------
        # Resolve Date & Time only when needed
        # ----------------------------------------

        if state["intent"] in ["appointment", "reschedule"]:
            self.resolve_date(state)
            self.resolve_time(state)

        print("Date :", state["appointment_date"])
        print("Time :", state["appointment_time"])

        return state

    # =====================================================
    # Conversation Memory Resolution
    # =====================================================

    def resolve_from_memory(self, state):

        intent = state["intent"]

        if intent in ["cancel", "reschedule"]:

            if state["appointment_id"]:

                print(
                    "Using Appointment ID :",
                    state["appointment_id"]
                )

        if intent in ["appointment", "reschedule"]:

            if state["doctor_name"]:

                print(
                    "Using Doctor :",
                    state["doctor_name"]
                )

        if intent == "medicine_lookup":

            if state["disease"]:

                print(
                    "Using Disease :",
                    state["disease"]
                )

    # =====================================================
    # Doctor Resolution
    # =====================================================

    def resolve_doctor(self, state):

        doctor_name = state["doctor_name"].strip().lower()

        if doctor_name == "":
            return

        doctors = self.loader.doctors

        match = doctors[
            doctors["Name"].str.lower() == doctor_name
        ]

        if match.empty:

            state["doctor_id"] = ""
            state["resolved"] = False
            state["resolver_message"] = "Doctor not found."

            return

        state["doctor_id"] = match.iloc[0]["Doctor ID"]

        print(
            f"Doctor Resolved : "
            f"{state['doctor_name']} -> "
            f"{state['doctor_id']}"
        )

    # =====================================================
    # Date Resolution
    # =====================================================

    def resolve_date(self, state):

        date = state["appointment_date"].strip().lower()

        if date == "":
            return

        if date == "today":

            state["appointment_date"] = (
                datetime.today()
            ).strftime("%Y-%m-%d")

        elif date == "tomorrow":

            state["appointment_date"] = (
                datetime.today() +
                timedelta(days=1)
            ).strftime("%Y-%m-%d")

    # =====================================================
    # Time Resolution
    # =====================================================

    def resolve_time(self, state):

        time = state["appointment_time"].strip().upper()

        if time == "":
            return

        formats = [
            "%I %p",
            "%I:%M %p",
            "%I%p",
            "%I:%M%p",
            "%H:%M"
        ]

        for fmt in formats:

            try:

                state["appointment_time"] = (
                    datetime.strptime(
                        time,
                        fmt
                    ).strftime("%H:%M")
                )

                return

            except:
                pass