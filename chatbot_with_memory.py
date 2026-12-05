import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

MODEL = "gemini-3.5-flash-lite"   # use the model name that works for you

config = types.GenerateContentConfig(
    system_instruction="You are a friendly tutor. Keep answers short.",
    temperature=0.7,
    max_output_tokens=500,
)

history = []   # this list IS the memory

print("Chat started. Type 'exit' to quit.\n")
while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"exit", "quit"}:
        break
    if not user_text:
        continue

    history.append(types.Content(role="user", parts=[types.Part(text=user_text)]))

    response = client.models.generate_content(
        model=MODEL,
        contents=history[-6:],        # send the WHOLE history every time
        config=config,
    )

    reply = response.text
    history.append(types.Content(role="model", parts=[types.Part(text=reply)]))

    print(f"AI: {reply}")
    print(f"   [tokens sent: {response.usage_metadata.prompt_token_count}]\n")