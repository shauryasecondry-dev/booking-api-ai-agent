class AvailabilityTool:
    """
    Handles doctor availability queries.
    """

    def __init__(self, loader):
        self.loader = loader

    # ---------------------------------------------------------
    # All Available Doctors
    # ---------------------------------------------------------

    def check_availability(self):

        doctors = self.loader.doctors

        if doctors is None:

            return {
                "success": False,
                "message": "Doctors database not loaded.",
                "data": {}
            }

        available = doctors[
            doctors["Status"].str.lower() == "available"
        ]

        if available.empty:

            return {
                "success": False,
                "message": "No doctors are currently available.",
                "data": {}
            }

        doctor_list = []

        for _, row in available.iterrows():

            doctor_list.append({

                "doctor_id": row["Doctor ID"],

                "name": row["Name"],

                "department": row["Department"],

                "specialization": row["Specialization"],

                "experience": row["Experience"],

                "next_slot": str(row["Next Available Slot"]),

                "slot_duration": row["Slot Duration"]

            })

        return {

            "success": True,

            "message": "Available doctors retrieved successfully.",

            "data": {

                "doctors": doctor_list

            }

        }

    # ---------------------------------------------------------
    # Doctors By Department
    # ---------------------------------------------------------

    def doctor_by_department(self, department):

        doctors = self.loader.doctors

        if doctors is None:

            return {
                "success": False,
                "message": "Doctors database not loaded.",
                "data": {}
            }

        result = doctors[

            (doctors["Department"].str.lower() == department.lower())

            &

            (doctors["Status"].str.lower() == "available")

        ]

        if result.empty:

            return {

                "success": False,

                "message": f"No available doctors found in {department}.",

                "data": {}

            }

        doctor_list = []

        for _, row in result.iterrows():

            doctor_list.append({

                "doctor_id": row["Doctor ID"],

                "name": row["Name"],

                "department": row["Department"],

                "specialization": row["Specialization"],

                "experience": row["Experience"],

                "next_slot": str(row["Next Available Slot"]),

                "slot_duration": row["Slot Duration"]

            })

        return {

            "success": True,

            "message": "Doctors found successfully.",

            "data": {

                "doctors": doctor_list

            }

        }

    # ---------------------------------------------------------
    # Doctor By Name
    # ---------------------------------------------------------

    def doctor_by_name(self, doctor_name):

        doctors = self.loader.doctors

        if doctors is None:

            return {

                "success": False,

                "message": "Doctors database not loaded.",

                "data": {}

            }

        result = doctors[
            doctors["Name"].str.lower().str.contains(
                doctor_name.lower(),
                na=False
            )
        ]

        if result.empty:

            return {

                "success": False,

                "message": f"Doctor '{doctor_name}' not found.",

                "data": {}

            }

        doctor_list = []

        for _, row in result.iterrows():

            doctor_list.append({

                "doctor_id": row["Doctor ID"],

                "name": row["Name"],

                "department": row["Department"],

                "specialization": row["Specialization"],

                "status": row["Status"],

                "experience": row["Experience"],

                "next_slot": str(row["Next Available Slot"]),

                "slot_duration": row["Slot Duration"]

            })

        return {

            "success": True,

            "message": "Doctor found successfully.",

            "data": {

                "doctors": doctor_list

            }

        }