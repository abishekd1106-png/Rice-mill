import edge_tts
import tempfile
import os

VOICE_MAP = {
    "ta": "ta-IN-PallaviNeural",
    "en": "en-IN-NeerjaNeural"
}


async def generate_speech(text: str, language: str = "en"):

    voice = VOICE_MAP.get(language, "en-IN-NeerjaNeural")

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    )

    temp.close()

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice
    )

    await communicate.save(temp.name)

    return temp.name