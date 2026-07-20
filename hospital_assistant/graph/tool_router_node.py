from memory.hospital_state import HospitalState

from tools.appointment import AppointmentTool
from tools.availability import AvailabilityTool
from tools.disease import DiseaseTool
from tools.medicine import MedicineTool
from tools.prescription import PrescriptionTool
from tools.emergency import EmergencyTool
from tools.reminder import ReminderTool


class ToolRouter:

    def __init__(self, loader):

        self.loader = loader

        self.appointment = AppointmentTool(loader)
        self.availability = AvailabilityTool(loader)
        self.disease = DiseaseTool(loader)
        self.medicine = MedicineTool(loader)
        self.prescription = PrescriptionTool(loader)
        self.emergency = EmergencyTool()
        self.reminder = ReminderTool(loader)

    # =====================================================
    # Main Router
    # =====================================================

    def run(self, state: HospitalState):

        print("\n========== TOOL ROUTER ==========\n")

        intent = state["intent"]

        if intent == "appointment":
            return self.handle_appointment(state)

        elif intent == "cancel":
            return self.handle_cancel(state)

        elif intent == "reschedule":
            return self.handle_reschedule(state)

        elif intent == "availability":
            return self.handle_availability(state)

        elif intent == "disease_lookup":
            return self.handle_disease(state)

        elif intent == "medicine_lookup":
            return self.handle_medicine(state)

        elif intent == "prescription":
            return self.handle_prescription(state)

        elif intent == "reminder":
            return self.handle_reminder(state)

        elif intent == "emergency":
            return self.handle_emergency(state)

        state["response"] = {
            "success": False,
            "message": "Unknown intent."
        }

        return state

    # =====================================================
    # Appointment
    # =====================================================

    def handle_appointment(self, state):

        # Doctor was not resolved
        if not state["doctor_id"]:

            state["response"] = {
                "success": False,
                "message": "Doctor not found."
            }

            state["tool_used"] = "Appointment Tool"
            state["status"] = "Completed"

            return state

        # Date or time missing - don't write a blank booking
        if not state["appointment_date"] or not state["appointment_time"]:

            state["response"] = {
                "success": False,
                "message": "I need a valid date and time to book this appointment - could you specify them?"
            }

            state["tool_used"] = "Appointment Tool"
            state["status"] = "Completed"

            return state

        patient_id = state["patient_id"] or "P001"

        result = self.appointment.book_appointment(

            patient_id=patient_id,

            doctor_id=state["doctor_id"],

            date=state["appointment_date"],

            time=state["appointment_time"]

        )

        if result["success"]:

            state["appointment_id"] = result["data"]["appointment_id"]

        state["response"] = result
        state["tool_used"] = "Appointment Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Cancel
    # =====================================================

    def handle_cancel(self, state):

        if not state["appointment_id"]:

            state["response"] = {
                "success": False,
                "message": "I need the appointment ID to cancel it - do you have it?"
            }

            state["tool_used"] = "Appointment Tool"
            state["status"] = "Completed"

            return state

        result = self.appointment.cancel_appointment(
            state["appointment_id"]
        )

        state["response"] = result
        state["tool_used"] = "Appointment Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Reschedule
    # =====================================================

    def handle_reschedule(self, state):

        if not state["appointment_id"]:

            state["response"] = {
                "success": False,
                "message": "I need the appointment ID to reschedule it - do you have it?"
            }

            state["tool_used"] = "Appointment Tool"
            state["status"] = "Completed"

            return state

        if not state["appointment_date"] or not state["appointment_time"]:

            state["response"] = {
                "success": False,
                "message": "I need a new date and time to reschedule this appointment - could you specify them?"
            }

            state["tool_used"] = "Appointment Tool"
            state["status"] = "Completed"

            return state

        result = self.appointment.reschedule_appointment(

            appointment_id=state["appointment_id"],

            new_date=state["appointment_date"],

            new_time=state["appointment_time"]

        )

        # Fill in the actual doctor for this appointment from the
        # data itself, rather than relying on session memory (which
        # may not know the doctor if this appointment wasn't booked
        # earlier in the same session).
        if result["success"]:

            appointments = self.loader.appointments
            doctors = self.loader.doctors

            row = appointments[
                appointments["Appointment ID"] == state["appointment_id"]
            ]

            if not row.empty:

                doctor_row = doctors[
                    doctors["Doctor ID"] == row.iloc[0]["Doctor ID"]
                ]

                if not doctor_row.empty:
                    state["doctor_name"] = doctor_row.iloc[0]["Name"]

        state["response"] = result
        state["tool_used"] = "Appointment Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Disease
    # =====================================================

    def handle_disease(self, state):

        disease_result = self.disease.find_disease(
            state["symptoms"]
        )

        medicine_result = None

        emergency_result = self.emergency.detect_emergency(

            symptoms=state["symptoms"],

            pregnant=state["pregnant"]

        )

        if disease_result["success"]:

            disease_name = disease_result["data"]["disease"]

            state["disease"] = disease_name

            medicine_result = self.medicine.get_medicine(
                disease_name
            )

        result = {

            "success": True,

            "message": "Analysis completed successfully.",

            "data": {

                "disease": disease_result,

                "medicine": medicine_result,

                "emergency": emergency_result

            }

        }

        state["response"] = result

        state["tool_used"] = (
            "Disease -> Medicine -> Emergency"
        )

        state["status"] = "Completed"

        return state

    # =====================================================
    # Medicine
    # =====================================================

    def handle_medicine(self, state):

        disease_name = state["disease"]

        result = None

        if disease_name:
            result = self.medicine.get_medicine(disease_name)

        # If we have no disease yet, OR the disease name didn't match
        # anything in medicines.csv, it may actually be a symptom
        # (e.g. entity extraction sometimes puts "headache" in the
        # disease field instead of symptoms). Try resolving it via
        # the disease tool's symptom matching before giving up.
        if not disease_name or (result and not result["success"]):

            candidate_symptoms = state["symptoms"] or (
                [disease_name] if disease_name else []
            )

            if candidate_symptoms:

                disease_result = self.disease.find_disease(
                    candidate_symptoms
                )

                if disease_result["success"]:

                    resolved_disease = disease_result["data"]["disease"]
                    state["disease"] = resolved_disease
                    result = self.medicine.get_medicine(resolved_disease)

        if result is None:
            result = self.medicine.get_medicine(disease_name)

        state["response"] = result
        state["tool_used"] = "Medicine Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Availability
    # =====================================================

    def handle_availability(self, state):

        result = self.availability.check_availability()

        state["response"] = result
        state["tool_used"] = "Availability Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Prescription
    # =====================================================

    def handle_prescription(self, state):

        patient_id = state["patient_id"] or "P001"

        result = self.prescription.get_prescription(
            patient_id
        )

        state["response"] = result
        state["tool_used"] = "Prescription Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Reminder
    # =====================================================

    def handle_reminder(self, state):

        result = self.reminder.send_both_reminders(
            state["appointment_id"]
        )

        state["response"] = result
        state["tool_used"] = "Reminder Tool"
        state["status"] = "Completed"

        return state

    # =====================================================
    # Emergency
    # =====================================================

    def handle_emergency(self, state):

        result = self.emergency.detect_emergency(

            symptoms=state["symptoms"],

            pregnant=state["pregnant"]

        )

        state["response"] = result
        state["tool_used"] = "Emergency Tool"
        state["status"] = "Completed"

        return state