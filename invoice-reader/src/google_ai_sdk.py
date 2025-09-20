import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=API_KEY)

class GoogleAISDK:
    def __init__(self, api_key):
        self.api_key = api_key

    def analyze_text(self, text):
        model = genai.GenerativeModel('gemini-1.5-flash') # Cambiado aquí
        response = model.generate_content(text)
        return response.text

    def analyze_image(self, image_path):
        # Code to interact with Google AI SDK for image analysis
        pass