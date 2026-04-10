from config import settings
from google import genai

client = genai.Client(api_key=settings.GEMINI_API_KEY)

print("Available models:")
for m in client.models.list():
    if "generateContent" in m.supported_actions:
        print(m.name)
