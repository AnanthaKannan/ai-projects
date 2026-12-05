import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
MODEL = "gemini-3.5-flash-lite"   # use the model name that works for you

BASE_PROMPT = "You are a friendly tutor. Keep answers short."
MAX_MESSAGES = 8    # when history passes this, compress the old part
KEEP_RECENT = 4     # always keep the last 4 messages as they are

summary = ""
history = []


def make_config():
    system = BASE_PROMPT
    if summary:
        system += f"\n\nSummary of the earlier conversation:\n{summary}"
    return types.GenerateContentConfig(
        system_instruction=system, temperature=0.7, max_output_tokens=500
    )


def summarize(old_messages, previous_summary):
    text = "\n".join(f"{m.role}: {m.parts[0].text}" for m in old_messages)
    print(f"OLD messages:\n{text}")

    prompt = (
        "Update the summary of a conversation. Keep names, facts, "
        "preferences and decisions. Maximum 5 lines.\n\n"
        f"Previous summary:\n{previous_summary or '(none)'}\n\n"
        f"New messages:\n{text}"
    )
    r = client.models.generate_content(model=MODEL, contents=prompt)
    return r.text.strip()


print("Chat started. Type 'exit' to quit.\n")
while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"exit", "quit"}:
        break
    if not user_text:
        continue

    history.append(types.Content(role="user", parts=[types.Part(text=user_text)]))

    response = client.models.generate_content(
        model=MODEL, contents=history, config=make_config()
    )
    reply = response.text
    history.append(types.Content(role="model", parts=[types.Part(text=reply)]))

    print(f"AI: {reply}")
    print(f"   [tokens sent: {response.usage_metadata.prompt_token_count}]\n")

    # Compress old messages when history gets too long
    if len(history) > MAX_MESSAGES:
        old = history[:-KEEP_RECENT]
        history = history[-KEEP_RECENT:]
        summary = summarize(old, summary)
        print(f"   [summary updated]\n   {summary}\n")