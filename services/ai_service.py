import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

def generate_itinerary(
    destination,
    duration,
    budget,
    interests
):

    prompt = f"""
You are an expert travel planner.

Create a detailed travel plan.

Destination: {destination}

Duration: {duration} days

Budget: {budget}

Interests: {interests}

Generate:

1. Day-wise itinerary
2. Budget breakdown
3. Hotels
4. Attractions
5. Local food
6. Travel tips

Format beautifully.
"""

    response = model.generate_content(prompt)

    return response.text