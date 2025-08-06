import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

# Your analyzer function
async def analyze_data(text: str) -> str:
    model = genai.GenerativeModel(model_name="models/gemini-1.5-flash-latest")
    response = model.generate_content(f"Analyze the following Indian market data and give trade insights:\n{text}")
    return response.text
