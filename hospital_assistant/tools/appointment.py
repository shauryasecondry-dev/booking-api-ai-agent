import pandas as pd


class AppointmentTool:

    def __init__(self, loader):
        self.loader = loader

    # ---------------------------------------------------------
    # Book Appointment
    # ---------------------------------------------------------

    def book_appointment(
        self,
        patient_id,
        doctor_id,
        date,
        time
    ):

        appointments = self.loader.appointments.copy()
        patients = self.loader.patients
        doctors = self.loader.doctors

        # ----------------------------
        # Standardize Date
        # ----------------------------

        try:
            date = pd.to_datetime(date).strftime("%Y-%m-%d")
        except Exception:
            pass

        # ----------------------------
        # Patient Exists?
        # ----------------------------

        if patient_id not in patients["Patient ID"].values:

            return {
                "success": False,
                "message": "Patient does not exist.",
                "data": {}
            }

        # ----------------------------
        # Doctor Exists?
        # ----------------------------

        if doctor_id not in doctors["Doctor ID"].values:

            return {
                "success": False,
                "message": "Doctor does not exist.",
                "data": {}
            }

        # ----------------------------
        # Doctor Available?
        # ----------------------------

        doctor = doctors[
            doctors["Doctor ID"] == doctor_id
        ]

        if doctor.iloc[0]["Status"].lower() != "available":

            return {
                "success": False,
                "message": "Doctor is not available.",
                "data": {}
            }

        # ----------------------------
        # Slot Already Booked?
        # ----------------------------

        booked = appointments[
            (appointments["Doctor ID"] == doctor_id)
            &
            (appointments["Date"].astype(str) == date)
            &
            (appointments["Time"].astype(str) == str(time))
            &
            (appointments["Status"].str.lower() == "booked")
        ]

        if not booked.empty:

            return {
                "success": False,
                "message": "Time slot already booked.",
                "data": {}
            }

        # ----------------------------
        # Generate Appointment ID
        # ----------------------------

        existing_ids = appointments["Appointment ID"].tolist()

        number = 1

        while f"A{number:03d}" in existing_ids:
            number += 1

        new_id = f"A{number:03d}"

        # ----------------------------
        # Create Appointment
        # ----------------------------

        new_row = {
            "Appointment ID": new_id,
            "Patient ID": patient_id,
            "Doctor ID": doctor_id,
            "Date": date,
            "Time": time,
            "Status": "Booked"
        }

        updated = appointments.copy()

        updated.loc[len(updated)] = new_row

        # ----------------------------
        # Save CSV
        # ----------------------------

        try:

            updated.to_csv(
                "data/appointments.csv",
                index=False
            )

        except PermissionError:

            return {
                "success": False,
                "message": (
                    "appointments.csv is currently open.\n"
                    "Please close Excel (or any program using the file) "
                    "and try again."
                ),
                "data": {}
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
                "data": {}
            }

        # ----------------------------
        # Reload Loader
        # ----------------------------

        self.loader.load_appointments()

        return {

            "success": True,

            "message": "Appointment booked successfully.",

            "data": {

                "appointment_id": new_id,

                "patient_id": patient_id,

                "doctor_id": doctor_id,

                "date": date,

                "time": time,

                "status": "Booked"
            }
        }

    # ---------------------------------------------------------
    # Cancel Appointment
    # ---------------------------------------------------------

    def cancel_appointment(self, appointment_id):

        appointments = self.loader.appointments.copy()

        index = appointments[
            appointments["Appointment ID"] == appointment_id
        ].index

        if len(index) == 0:

            return {
                "success": False,
                "message": "Appointment not found.",
                "data": {}
            }

        updated = appointments.copy()

        updated.loc[index, "Status"] = "Cancelled"

        try:

            updated.to_csv(
                "data/appointments.csv",
                index=False
            )

        except PermissionError:

            return {
                "success": False,
                "message": (
                    "appointments.csv is currently open.\n"
                    "Please close Excel and try again."
                ),
                "data": {}
            }

        self.loader.load_appointments()

        return {

            "success": True,

            "message": "Appointment cancelled successfully.",

            "data": {

                "appointment_id": appointment_id,

                "status": "Cancelled"
            }
        }

    # ---------------------------------------------------------
    # Reschedule Appointment
    # ---------------------------------------------------------

    def reschedule_appointment(
        self,
        appointment_id,
        new_date,
        new_time
    ):

        appointments = self.loader.appointments.copy()

        try:
            new_date = pd.to_datetime(
                new_date
            ).strftime("%Y-%m-%d")
        except Exception:
            pass

        index = appointments[
            appointments["Appointment ID"] == appointment_id
        ].index

        if len(index) == 0:

            return {
                "success": False,
                "message": "Appointment not found.",
                "data": {}
            }

        updated = appointments.copy()

        updated.loc[index, "Date"] = new_date
        updated.loc[index, "Time"] = new_time

        try:

            updated.to_csv(
                "data/appointments.csv",
                index=False
            )

        except PermissionError:

            return {
                "success": False,
                "message": (
                    "appointments.csv is currently open.\n"
                    "Please close Excel and try again."
                ),
                "data": {}
            }

        self.loader.load_appointments()

        return {

            "success": True,

            "message": "Appointment rescheduled successfully.",

            "data": {

                "appointment_id": appointment_id,

                "date": new_date,

                "time": new_time,

                "status": "Rescheduled"

            }
        }