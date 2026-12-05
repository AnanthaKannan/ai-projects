## AI

python3.11 -m venv chatbot_env
source chatbot_env/bin/activate
python --version


pip install -r requirements.txt

cp .env.example .env
# Add your Google AI Studio API key to .env as GOOGLE_API_KEY=...

python chatbot.py

https://aistudio.google.com/app/api-keys



------------------------------------ Prject Planning ----------------------

1. Ask-anything CLI (1 evening)
A Node script that sends your question to an AI model through an API and prints the answer.
You learn: what a model really is, how prompts work, and what tokens and temperature do.

2. Chatbot with memory (2–3 days)
Turn it into a small chat app. Notice that the model forgets everything between calls, so you have to send the history yourself.
You learn: context window and system prompts. This is when "the model is just an engine" becomes obvious.

3. Structured extractor (2 days)
Paste in messy text, like an invoice or an email, and get clean JSON back.
You learn: prompting for reliable output and validating the result with Zod. This is the most useful skill in real AI apps.

4. Chat with your own documents (1 week)
Ask questions about a PDF or notes, and the answer comes from your files. You'll split the text into chunks, turn them into embeddings, store them in MongoDB or a vector store, and retrieve the relevant pieces.
You learn: embeddings, vector search and RAG.

5. A small agent (1 week)
Give the model 2–3 tools, such as "get weather", "search my notes" and "save a task". Let it decide which tool to call and loop until it finishes.
You learn: tool calling, the agent loop and planning. This is the "engine becomes a car" step.

6. Ship one in a mobile app (optional)
Put one of these behind a Node/Express endpoint and call it from React Native.

If you want to learn faster, build everything as one personal assistant app that grows with each step, instead of five separate projects. It also gives you a portfolio piece.

Before project 1, one question: what would you find fun to build? For example, something for your kids' learning tools, notes, finance, or a study helper. If the projects are about something you care about, you'll finish them. If you have no preference, I'll pick a default and we can start step 1 right now with the code.