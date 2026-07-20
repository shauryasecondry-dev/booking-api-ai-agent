class PrescriptionTool:
    """
    Retrieves prescription details for a patient.
    """

    def __init__(self, loader):
        self.loader = loader

    # ---------------------------------------------------------
    # Get Prescription
    # ---------------------------------------------------------

    def get_prescription(self, patient_id):

        prescriptions = self.loader.prescriptions
        patients = self.loader.patients

        # ---------------------------------------------------------
        # Database Loaded?
        # ---------------------------------------------------------

        if prescriptions is None:

            return {
                "success": False,
                "message": "Prescription database not loaded.",
                "data": {}
            }

        # ---------------------------------------------------------
        # Patient Exists?
        # ---------------------------------------------------------

        if patient_id not in patients["Patient ID"].values:

            return {
                "success": False,
                "message": "Patient not found.",
                "data": {}
            }

        # ---------------------------------------------------------
        # Find Prescriptions
        # ---------------------------------------------------------

        result = prescriptions[
            prescriptions["Patient ID"] == patient_id
        ]

        if result.empty:

            return {
                "success": False,
                "message": "No prescription found.",
                "data": {}
            }

        # ---------------------------------------------------------
        # Build Prescription List
        # ---------------------------------------------------------

        prescription_list = []

        for _, row in result.iterrows():

            prescription_list.append({

                "prescription_id": row["Prescription ID"],

                "patient_id": row["Patient ID"],

                "doctor_id": row["Doctor ID"],

                "disease": row["Disease"],

                "medicine": row["Medicine"],

                "date": str(row["Date"])

            })

        # ---------------------------------------------------------
        # Return
        # ---------------------------------------------------------

        return {

            "success": True,

            "message": "Prescription retrieved successfully.",

            "data": {

                "total_prescriptions": len(prescription_list),

                "prescriptions": prescription_list

            }
        }