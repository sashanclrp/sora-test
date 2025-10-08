from datetime import datetime
from pathlib import Path

from openai import OpenAI

from app.config import OPENAI_API_KEY
from app.video_storage import store_video_content

MEDIA_DIR = Path(__file__).resolve().parent.parent / "media"

client = OpenAI(api_key=OPENAI_API_KEY)
page = client.videos.list()
videos = page.data
print("List of videos:")
video_ids = []
for video in videos:
    print(" - " + video.id)
    video_ids.append(video.id)

print("\n\n" + "Retrieve a video:")
for video_id in video_ids:
    video = client.videos.retrieve(
        video_id,
    )

    expires_at_str = (
        video.expires_at.isoformat()
        if isinstance(video.expires_at, datetime)
        else str(video.expires_at)
        if video.expires_at is not None
        else "None"
    )
    print(f"{video.id} - {video.status} - {expires_at_str}")
    # Convert expires_at to ISO format if it's a timestamp (int or float)
    if isinstance(video.expires_at, (int, float)):
        expires_at_iso = datetime.fromtimestamp(video.expires_at).isoformat()
    elif isinstance(video.expires_at, datetime):
        expires_at_iso = video.expires_at.isoformat()
    elif video.expires_at is not None:
        expires_at_iso = str(video.expires_at)
    else:
        expires_at_iso = "None"
    print(f"Expires at (ISO): {expires_at_iso}")

    if video.status == "completed":
        saved_path = store_video_content(client, video.id, destination_dir=MEDIA_DIR)
        print(f"Saved video content to {saved_path}")
    else:
        print("Video not ready for download yet.")
