class MedicineTool:
    """
    Finds medicines for a given disease.
    """

    def __init__(self, loader):
        self.loader = loader

    # ---------------------------------------------------------
    # Get Medicine
    # ---------------------------------------------------------

    def get_medicine(self, disease_name):

        medicines = self.loader.medicines

        if medicines is None:

            return {
                "success": False,
                "message": "Medicine database not loaded.",
                "data": {}
            }

        if disease_name is None or disease_name.strip() == "":

            return {
                "success": False,
                "message": "Disease name not provided.",
                "data": {}
            }

        result = medicines[
            medicines["Disease"].str.lower() ==
            disease_name.lower()
        ]

        if result.empty:

            return {
                "success": False,
                "message": f"No medicine found for '{disease_name}'.",
                "data": {}
            }

        medicines_list = []

        for _, row in result.iterrows():

            medicines_list.append({

                "medicine": row["Medicine"],

                "dosage": row["Dosage"],

                "frequency": row["Frequency"],

                "duration": row["Duration"]

            })

        return {

            "success": True,

            "message": "Medicine found successfully.",

            "data": {

                "disease": disease_name,

                "medicines": medicines_list

            }

        }