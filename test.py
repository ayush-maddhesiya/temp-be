from google import generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=API_KEY)

try:
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content("Say 'hello world' in German.")
    print("RESPONSE:", response.text)
except Exception as e:
    print("ERROR:", e)
