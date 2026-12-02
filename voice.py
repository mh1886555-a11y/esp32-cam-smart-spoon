
import asyncio
import edge_tts
from playsound import playsound
import os
import uuid

async def speak(text, language="ar"):
    if language == "en":
        voice = "en-US-GuyNeural"
    else:
        voice = "ar-EG-SalmaNeural"

    filename = f"voice_{uuid.uuid4().hex}.mp3"

    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(filename)
        playsound(filename)

    finally:
        if os.path.exists(filename):
            try:
                os.remove(filename)
            except PermissionError:
                pass
