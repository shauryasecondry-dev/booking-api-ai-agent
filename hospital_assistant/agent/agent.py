import os
import pandas as pd
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Read the CSV file
doctors_df = pd.read_csv("doctors.csv")
print(doctors_df)

# Get the API key
groq_api_key = os.getenv("GROQ_API_KEY")

if groq_api_key:
    print("✅ Groq API Key Loaded Successfully!")
else:
    print("❌ API Key Not Found!")