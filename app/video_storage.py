from __future__ import annotations

from pathlib import Path
from typing import Literal, Optional

from openai import OpenAI

# Default storage directory set to the repository-level media folder.
MEDIA_DIR = Path(__file__).resolve().parent.parent / "media"


Variant = Literal["video", "thumbnail", "spritesheet"]


def store_video_content(
    client: OpenAI,
    video_id: str,
    *,
    destination_dir: Path | str = MEDIA_DIR,
    filename: Optional[str] = None,
    file_format: Optional[str] = None,
    variant: Optional[Variant] = None,
    chunk_size: int = 1024 * 1024,
) -> Path:
    """Download a video from the OpenAI Videos API and persist it locally.

    Parameters
    ----------
    client
        An authenticated OpenAI client instance.
    video_id
        Identifier returned by `client.videos.create`.
    destination_dir
        Directory where the video file should be written.
    filename
        Optional filename (without directory). Defaults to `<video_id>.<file_format>`.
    file_format
        File extension used when writing to disk. Defaults to an extension derived
        from the selected variant ("mp4" for the default video asset).
    variant
        Optional `variant` query parameter accepted by
        `client.videos.download_content` ("video", "thumbnail", "spritesheet").
    chunk_size
        Size, in bytes, for streaming chunks when the SDK yields an iterator.

    Returns
    -------
    Path
        Location of the saved video file.
    """

    target_dir = Path(destination_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    # Resolve a sensible extension if the caller does not provide one.
    if file_format is None:
        file_format = _default_extension_for_variant(variant)

    resolved_filename = filename or f"{video_id}.{file_format}"
    if not resolved_filename.endswith(f".{file_format}"):
        resolved_filename = f"{resolved_filename}.{file_format}"

    output_path = target_dir / resolved_filename

    if variant is not None:
        response = client.videos.download_content(video_id=video_id, variant=variant)
    else:
        response = client.videos.download_content(video_id=video_id)

    _write_binary_response(response, output_path, chunk_size)

    return output_path


def _write_binary_response(response, output_path: Path, chunk_size: int) -> None:
    """Persist binary payloads from the OpenAI SDK to disk."""

    # Stainless-generated SDK responses expose helpers for direct file writes.
    if hasattr(response, "write_to_file"):
        response.write_to_file(output_path)
        return

    # Some responses provide a streaming iterator.
    if hasattr(response, "iter_bytes"):
        with output_path.open("wb") as file_handle:
            for chunk in response.iter_bytes(chunk_size=chunk_size):
                if chunk:
                    file_handle.write(chunk)
        return

    # Fallback to reading the raw body attributes the SDK exposes.
    data = None
    if hasattr(response, "read"):
        data = response.read()
    elif hasattr(response, "content"):
        data = response.content
    elif hasattr(response, "body"):
        data = response.body
    elif hasattr(response, "data"):
        data = response.data

    if data is None:
        data = response  # Last resort: assume the response is already bytes-like.

    if isinstance(data, (bytes, bytearray)):
        payload = data
    else:
        payload = bytes(data)

    with output_path.open("wb") as file_handle:
        file_handle.write(payload)


def _default_extension_for_variant(variant: Optional[Variant]) -> str:
    if variant == "thumbnail":
        return "png"
    if variant == "spritesheet":
        return "json"
    return "mp4"
