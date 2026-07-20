import os
import pandas as pd


class DataLoader:
    """
    Loads all hospital CSV files into Pandas DataFrames.
    """

    def __init__(self, data_folder="data"):
        self.data_folder = data_folder

        self.doctors = None
        self.nurses = None
        self.patients = None
        self.appointments = None
        self.diseases = None
        self.symptoms = None
        self.medicines = None
        self.prescriptions = None

    def _load_csv(self, filename):
        """
        Helper function to load a CSV file.
        """

        filepath = os.path.join(self.data_folder, filename)

        try:
            df = pd.read_csv(filepath)
            print(f"[OK] Loaded {filename}")
            return df

        except FileNotFoundError:
            print(f"[ERROR] File not found: {filename}")
            return None

        except Exception as e:
            print(f"[ERROR] Error loading {filename}: {e}")
            return None

    def load_doctors(self):
        self.doctors = self._load_csv("doctors.csv")
        return self.doctors

    def load_nurses(self):
        self.nurses = self._load_csv("nurses.csv")
        return self.nurses

    def load_patients(self):
        self.patients = self._load_csv("patients.csv")
        return self.patients

    def load_appointments(self):
        self.appointments = self._load_csv("appointments.csv")
        return self.appointments

    def load_diseases(self):
        self.diseases = self._load_csv("diseases.csv")
        return self.diseases

    def load_symptoms(self):
        self.symptoms = self._load_csv("symptoms.csv")
        return self.symptoms

    def load_medicines(self):
        self.medicines = self._load_csv("medicines.csv")
        return self.medicines

    def load_prescriptions(self):
        self.prescriptions = self._load_csv("prescriptions.csv")
        return self.prescriptions

    def load_all_data(self):
        """
        Load all CSV files into memory.
        """

        print("\n========== Loading Hospital Database ==========\n")

        self.load_doctors()
        self.load_nurses()
        self.load_patients()
        self.load_appointments()
        self.load_diseases()
        self.load_symptoms()
        self.load_medicines()
        self.load_prescriptions()

        # ----------------------------------------------------
        # Convert date columns to datetime
        # ----------------------------------------------------

        if self.appointments is not None:
            self.appointments["Date"] = pd.to_datetime(
                self.appointments["Date"],
                errors="coerce"
            )

        if self.prescriptions is not None:
            self.prescriptions["Date"] = pd.to_datetime(
                self.prescriptions["Date"],
                errors="coerce"
            )

        if self.doctors is not None:
            self.doctors["Next Available Slot"] = pd.to_datetime(
                self.doctors["Next Available Slot"],
                format="%Y-%m-%d %H:%M",
                errors="coerce"
            )

        print("\n========== Database Loaded Successfully ==========\n")

    def get_summary(self):
        """
        Display summary of loaded datasets.
        """

        print("\n========== DATA SUMMARY ==========\n")

        datasets = {
            "Doctors": self.doctors,
            "Nurses": self.nurses,
            "Patients": self.patients,
            "Appointments": self.appointments,
            "Diseases": self.diseases,
            "Symptoms": self.symptoms,
            "Medicines": self.medicines,
            "Prescriptions": self.prescriptions
        }

        for name, df in datasets.items():
            if df is not None:
                print(f"{name:<15}: {len(df)} records")
            else:
                print(f"{name:<15}: Not Loaded")

        print("\n==============================================\n")