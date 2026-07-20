class ConversationMemory:

    def __init__(self):

        self.last_patient_id = "P001"

        self.last_patient_name = ""

        self.last_appointment_id = ""

        self.last_doctor_id = ""

        self.last_doctor_name = ""

        self.last_disease = ""

        self.last_medicine = ""

        self.last_symptoms = []

    def clear(self):

        self.__init__()