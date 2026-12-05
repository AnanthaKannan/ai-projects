## AI

python3.11 -m venv chatbot_env
source chatbot_env/bin/activate
python --version


pip install -r requirements.txt

cp .env.example .env
# Add your Google AI Studio API key to .env as GOOGLE_API_KEY=...

python chatbot.py

https://aistudio.google.com/app/api-keys