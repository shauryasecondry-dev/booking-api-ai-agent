import pandas as pd

from memory.hospital_state import HospitalState


def response_node(state: HospitalState) -> HospitalState:

    print("\n========== RESPONSE NODE ==========\n")

    result = state["response"]

    if result is None:

        state["response"] = "No response generated."

        return state

    # ==========================================================
    # Dictionary Response
    # ==========================================================

    if isinstance(result, dict):

        if not result.get("success", False):

            state["response"] = result.get(
                "message",
                "Unknown Error"
            )

            return state

        data = result.get("data", {})

        # ======================================================
        # Appointment Responses
        # ======================================================

        if "appointment_id" in data:

            # -----------------------------
            # Booking
            # -----------------------------

            if "date" in data and "time" in data:

                title = "APPOINTMENT CONFIRMED"

                if data.get("status") == "Rescheduled":
                    title = "APPOINTMENT RESCHEDULED"

                state["response"] = (
                    "========================================\n"
                    f"     {title}\n"
                    "========================================\n\n"
                    f"Doctor : {state['doctor_name']}\n\n"
                    f"Appointment ID : {data['appointment_id']}\n\n"
                    f"Date : {data['date']}\n\n"
                    f"Time : {data['time']}\n\n"
                    f"Status : {data.get('status', '')}"
                )

                return state

            # -----------------------------
            # Cancellation
            # -----------------------------

            if data["status"].lower() == "cancelled":

                state["response"] = (
                    "========================================\n"
                    "    APPOINTMENT CANCELLED\n"
                    "========================================\n\n"
                    f"Appointment ID : {data['appointment_id']}\n\n"
                    f"Status : {data['status']}"
                )

                return state

            # -----------------------------
            # Generic Appointment Response
            # -----------------------------

            state["response"] = result.get(
                "message",
                "Appointment updated."
            )

            return state

        # ======================================================
        # Disease -> Medicine -> Emergency
        # ======================================================

        if (
            "disease" in data
            and
            "medicine" in data
            and
            "emergency" in data
        ):

            disease = data["disease"]
            medicine = data["medicine"]
            emergency = data["emergency"]

            reply = (
                "========================================\n"
                "        MEDICAL ANALYSIS\n"
                "========================================\n\n"
            )

            if disease["success"]:

                d = disease["data"]

                reply += (
                    f"Possible Disease : {d['disease']}\n"
                    f"Department : {d['department']}\n"
                    f"Severity : {d['severity']}\n"
                    f"Matched Symptoms : {', '.join(d['matched_symptoms'])}\n\n"
                )

            if medicine and medicine["success"]:

                reply += (
                    "----------------------------------------\n"
                    "Recommended Medicines\n"
                    "----------------------------------------\n\n"
                )

                for med in medicine["data"]["medicines"]:

                    reply += (
                        f"Medicine : {med['medicine']}\n"
                        f"Dosage : {med['dosage']}\n"
                        f"Frequency : {med['frequency']}\n"
                        f"Duration : {med['duration']}\n\n"
                    )

            e = emergency["data"]

            reply += (
                "----------------------------------------\n"
                "Emergency Status\n"
                "----------------------------------------\n\n"
            )

            if e["emergency"]:

                reply += (
                    f"Priority : {e['priority']}\n"
                    f"Reason : {e['reason']}\n\n"
                    f"{e['instructions']}"
                )

            else:

                reply += "No emergency detected."

            state["response"] = reply

            return state

        # ======================================================
        # Medicine
        # ======================================================

        if "medicines" in data:

            reply = f"Medicine for {data['disease']}\n\n"

            for med in data["medicines"]:

                reply += (
                    f"Medicine : {med['medicine']}\n"
                    f"Dosage : {med['dosage']}\n"
                    f"Frequency : {med['frequency']}\n"
                    f"Duration : {med['duration']}\n\n"
                )

            state["response"] = reply

            return state

        # ======================================================
        # Available Doctors
        # ======================================================

        if "doctors" in data:

            reply = (
                "========================================\n"
                "       AVAILABLE DOCTORS\n"
                "========================================\n\n"
            )

            for doctor in data["doctors"]:

                reply += (
                    f"{doctor['name']}\n"
                    f"Department : {doctor['department']}\n"
                    f"Specialization : {doctor['specialization']}\n"
                    f"Experience : {doctor['experience']}\n"
                    f"Next Slot : {doctor['next_slot']}\n\n"
                )

            state["response"] = reply

            return state

        # ======================================================
        # Prescription
        # ======================================================

        if "prescriptions" in data:

            reply = (
                "========================================\n"
                "      PRESCRIPTION DETAILS\n"
                "========================================\n\n"
            )

            for p in data["prescriptions"]:

                date = p["date"]

                if hasattr(date, "strftime"):
                    date = date.strftime("%Y-%m-%d")
                else:
                    date = str(date).split(" ")[0]

                reply += (
                    f"Prescription ID : {p['prescription_id']}\n"
                    f"Doctor ID : {p['doctor_id']}\n"
                    f"Disease : {p['disease']}\n"
                    f"Medicine : {p['medicine']}\n"
                    f"Date : {date}\n\n"
                )

            state["response"] = reply

            return state

        # ======================================================
        # Reminder
        # ======================================================

        if "patient" in data and "doctor" in data:

            p = data["patient"]
            d = data["doctor"]

            state["response"] = (
                "========================================\n"
                "          REMINDERS\n"
                "========================================\n\n"
                f"{p['text']}\n\n"
                f"{d['text']}"
            )

            return state

        state["response"] = result.get(
            "message",
            "Operation completed."
        )

        return state

    # ==========================================================
    # DataFrame
    # ==========================================================

    if isinstance(result, pd.DataFrame):

        if result.empty:

            state["response"] = "No records found."

            return state

        state["response"] = result.to_string(index=False)

        return state

    # ==========================================================
    # String
    # ==========================================================

    state["response"] = str(result)

    return state