from google import genai
from adaptive_agent.config.settings import GOOGLE_API_KEY

# Initialize Google GenAI client
client = genai.Client(api_key=GOOGLE_API_KEY)

def run_agent(query: str) -> str:
    """Call Gemini model with a simple query"""
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",  # lightweight + fast model for testing
            contents=[{"role": "user", "parts": [{"text": query}]}]
        )
        return response.text
    except Exception as e:
        return f"[Error calling Gemini: {e}]"
