class ReminderTool:
    """
    Handles appointment reminders for patients and doctors.
    """

    def __init__(self, loader):
        self.loader = loader

    # ---------------------------------------------------------
    # Patient Reminder
    # ---------------------------------------------------------

    def send_patient_reminder(self, appointment_id):

        appointments = self.loader.appointments
        patients = self.loader.patients

        appointment = appointments[
            appointments["Appointment ID"] == appointment_id
        ]

        if appointment.empty:

            return {
                "success": False,
                "message": "Appointment not found.",
                "data": {}
            }

        appointment = appointment.iloc[0]

        patient = patients[
            patients["Patient ID"] == appointment["Patient ID"]
        ]

        if patient.empty:

            return {
                "success": False,
                "message": "Patient not found.",
                "data": {}
            }

        patient = patient.iloc[0]

        return {

            "success": True,

            "message": "Patient reminder generated successfully.",

            "data": {

                "recipient": patient["Name"],

                "type": "Patient Reminder",

                "appointment_id": appointment_id,

                "date": str(appointment["Date"])[:10],

                "time": appointment["Time"],

                "text": (
                    f"Hello {patient['Name']}, "
                    f"this is a reminder that you have an appointment "
                    f"on {str(appointment['Date'])[:10]} "
                    f"at {appointment['Time']}."
                )
            }
        }

    # ---------------------------------------------------------
    # Doctor Reminder
    # ---------------------------------------------------------

    def send_doctor_reminder(self, appointment_id):

        appointments = self.loader.appointments
        doctors = self.loader.doctors

        appointment = appointments[
            appointments["Appointment ID"] == appointment_id
        ]

        if appointment.empty:

            return {
                "success": False,
                "message": "Appointment not found.",
                "data": {}
            }

        appointment = appointment.iloc[0]

        doctor = doctors[
            doctors["Doctor ID"] == appointment["Doctor ID"]
        ]

        if doctor.empty:

            return {
                "success": False,
                "message": "Doctor not found.",
                "data": {}
            }

        doctor = doctor.iloc[0]

        return {

            "success": True,

            "message": "Doctor reminder generated successfully.",

            "data": {

                "recipient": doctor["Name"],

                "type": "Doctor Reminder",

                "appointment_id": appointment_id,

                "date": str(appointment["Date"])[:10],

                "time": appointment["Time"],

                "text": (
                    f"Hello {doctor['Name']}, "
                    f"you have an appointment scheduled on "
                    f"{str(appointment['Date'])[:10]} "
                    f"at {appointment['Time']}."
                )
            }
        }

    # ---------------------------------------------------------
    # Both Reminders
    # ---------------------------------------------------------

    def send_both_reminders(self, appointment_id):

        patient = self.send_patient_reminder(
            appointment_id
        )

        doctor = self.send_doctor_reminder(
            appointment_id
        )

        if not patient["success"]:

            return patient

        if not doctor["success"]:

            return doctor

        return {

            "success": True,

            "message": "Reminders generated successfully.",

            "data": {

                "patient": patient["data"],

                "doctor": doctor["data"]

            }
        }