import json
from datetime import datetime, timezone
from pathlib import Path
from config import OUTPUT_DIR
from news import get_headlines, utc_stamp
from writer import make_script
from voice import make_voice
from video import make_video

def main():
    headlines = get_headlines()
    slot = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M")
    content = make_script(headlines)
    audio = OUTPUT_DIR / f"voice-{slot}.mp3"
    video = OUTPUT_DIR / f"global-market-{slot}.mp4"
    make_voice(content["script"], audio)
    make_video(content["title"], content["script"], audio, video)
    metadata = {
        **content,
        "created_at": utc_stamp(),
        "news_sources": [
            {"title": h["title"], "source": h["source"], "url": h["link"],
             "published": h["published"]} for h in headlines
        ],
        "video": video.name
    }
    (OUTPUT_DIR / f"metadata-{slot}.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Video created: {video}")

if __name__ == "__main__":
    main()
