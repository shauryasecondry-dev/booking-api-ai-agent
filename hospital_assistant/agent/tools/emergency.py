class EmergencyTool:
    """
    Detects emergency situations where the AI must immediately
    escalate the case to medical staff.
    """

    def __init__(self):

        self.emergency_symptoms = [

            "chest pain",

            "shortness of breath",

            "difficulty breathing",

            "heavy bleeding",

            "unconscious",

            "seizure",

            "stroke",

            "heart attack",

            "fainting",

            "loss of consciousness",

            "severe burns",

            "severe allergic reaction",

            "anaphylaxis",

            "cardiac arrest"

        ]

    # ---------------------------------------------------------
    # Emergency Detection
    # ---------------------------------------------------------

    def detect_emergency(

        self,

        symptoms,

        pregnant=False

    ):

        symptoms = [

            symptom.lower().strip()

            for symptom in symptoms

        ]

        matched = []

        for symptom in symptoms:

            if symptom in self.emergency_symptoms:

                matched.append(symptom)

        # ---------------------------------------------------------
        # Pregnancy Override
        # ---------------------------------------------------------

        if pregnant:

            return {

                "success": True,

                "message": "Emergency case detected.",

                "data": {

                    "emergency": True,

                    "priority": "HIGH",

                    "reason": "Pregnancy Override",

                    "matched_symptoms": matched,

                    "instructions": (

                        "Pregnant patient detected.\n"

                        "AI assistance has been limited.\n"

                        "Please contact a doctor and nurse immediately."

                    )

                }

            }

        # ---------------------------------------------------------
        # Critical Symptoms
        # ---------------------------------------------------------

        if matched:

            return {

                "success": True,

                "message": "Emergency case detected.",

                "data": {

                    "emergency": True,

                    "priority": "HIGH",

                    "reason": "Critical Symptoms",

                    "matched_symptoms": matched,

                    "instructions": (

                        "Emergency symptoms detected.\n"

                        "Immediate medical attention is required.\n"

                        "Doctor and nurse should take over."

                    )

                }

            }

        # ---------------------------------------------------------
        # Normal Case
        # ---------------------------------------------------------

        return {

            "success": True,

            "message": "No emergency detected.",

            "data": {

                "emergency": False,

                "priority": "NORMAL",

                "reason": None,

                "matched_symptoms": [],

                "instructions": "No emergency detected."

            }

        }