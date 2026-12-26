import asyncio, os
import pyaudio
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"),
                      http_options={"api_version": "v1beta"})

async def main():
    pa = pyaudio.PyAudio()
    mic = pa.open(format=pyaudio.paInt16, channels=1, rate=16000,
                  input=True, frames_per_buffer=1024)
    speaker = pa.open(format=pyaudio.paInt16, channels=1, rate=24000, output=True)
    queue = asyncio.Queue()

    async with client.aio.live.connect(
        model="gemini-live-1",
        config={"response_modalities": ["AUDIO"]},
    ) as session:

        async def send():
            while True:
                data = await asyncio.to_thread(mic.read, 1024, exception_on_overflow=False)
                await session.send_realtime_input(
                    audio={"data": data, "mime_type": "audio/pcm;rate=16000"})

        async def receive():
            while True:
                async for r in session.receive():
                    sc = r.server_content
                    if not sc:
                        continue
                    if sc.interrupted:          # you spoke over it
                        while not queue.empty():
                            queue.get_nowait()
                    if sc.model_turn:
                        for part in sc.model_turn.parts:
                            if part.inline_data:
                                queue.put_nowait(part.inline_data.data)

        async def play():
            while True:
                await asyncio.to_thread(speaker.write, await queue.get())

        print("Speak now. Ctrl+C to quit.")
        await asyncio.gather(send(), receive(), play())

asyncio.run(main())