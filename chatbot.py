import os

from google import genai
from google.genai import types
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
            contents=user_input,
            # config=types.GenerateContentConfig(
            #     system_instruction="You are a friendly tutor. Keep answers short and simple.",
            #     temperature=0.7,
            #     max_output_tokens=50,
            # ),
        )

        print("Gemini:", response.text)

        usage = response.usage_metadata
        if usage is None:
            print("Token usage: unavailable")
        else:
            prompt_tokens = usage.prompt_token_count
            response_tokens = usage.candidates_token_count
            total_tokens = usage.total_token_count
            print(
                "Tokens used - "
                f"prompt: {prompt_tokens if prompt_tokens is not None else 'unavailable'}, "
                f"response: {response_tokens if response_tokens is not None else 'unavailable'}, "
                f"total: {total_tokens if total_tokens is not None else 'unavailable'}"
            )


    except Exception as e:
        print("Error:", e)
