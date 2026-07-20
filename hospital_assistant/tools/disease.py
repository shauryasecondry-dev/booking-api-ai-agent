class DiseaseTool:
    """
    Finds the most likely disease based on patient symptoms.
    """

    def __init__(self, loader):
        self.loader = loader

    def find_disease(self, patient_symptoms):

        diseases = self.loader.diseases

        if diseases is None:

            return {
                "success": False,
                "message": "Disease database not loaded.",
                "data": {}
            }

        if len(patient_symptoms) == 0:

            return {
                "success": False,
                "message": "No symptoms were provided.",
                "data": {}
            }

        best_match = None
        highest_score = 0

        for _, row in diseases.iterrows():

            disease_symptoms = [

                symptom.strip().lower()

                for symptom in str(
                    row["Symptoms"]
                ).split(";")

            ]

            matched = []

            score = 0

            for symptom in patient_symptoms:

                symptom = symptom.lower().strip()

                if symptom in disease_symptoms:

                    matched.append(symptom)

                    score += 1

            if score > highest_score:

                highest_score = score

                best_match = {

                    "disease": row["Disease Name"],

                    "department": row["Department"],

                    "severity": row["Severity"],

                    "matched_symptoms": matched,

                    "match_score": score

                }

        if best_match is None:

            return {

                "success": False,

                "message": "No matching disease found.",

                "data": {}

            }

        return {

            "success": True,

            "message": "Disease identified successfully.",

            "data": best_match

        }