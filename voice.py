import asyncio
import edge_tts
from config import VOICE

async def _save(text, path):
    communicate = edge_tts.Communicate(text, VOICE, rate="+0%", volume="+0%")
    await communicate.save(str(path))

def make_voice(text, path):
    asyncio.run(_save(text, path))
