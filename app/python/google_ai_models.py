from google import genai
import os

api_key = os.getenv("GEMINI_API_KEY")
# print(api_key)
client = genai.Client(api_key=api_key)
for model in client.models.list():
    print(model.name)