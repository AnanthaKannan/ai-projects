import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("GOOGLE_API_KEY is missing. Add it to your .env file.")

client = genai.Client(api_key=api_key)

print("Welcome to the Gemini Chatbot! Type 'exit' to quit.")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_input
        )

        print("Gemini:", response.text)

    except Exception as e:
        print("Error:", e)
