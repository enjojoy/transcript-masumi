#!/usr/bin/env python3
import logging
import os
import re
import tempfile

logger = logging.getLogger(__name__)


def extract_gdrive_file_id(url: str) -> str | None:
    """Extract Google Drive file ID from various URL formats."""
    patterns = [
        r"/file/d/([a-zA-Z0-9_-]+)",
        r"id=([a-zA-Z0-9_-]+)",
        r"/open\?id=([a-zA-Z0-9_-]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def download_gdrive_file(file_id: str, dest_path: str) -> None:
    """Download a Google Drive file using gdown."""
    import gdown
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, dest_path, quiet=False, fuzzy=True)


async def process_job(identifier_from_purchaser: str, input_data: dict) -> str:
    """
    Transcribe a video from a Google Drive link using faster-whisper.

    Returns a transcript with timestamps in seconds.
    """
    from faster_whisper import WhisperModel

    gdrive_url = input_data.get("gdrive_url", "").strip()
    model_size = input_data.get("model_size", "base").strip() or "base"

    if not gdrive_url:
        return "Error: No Google Drive URL provided."

    file_id = extract_gdrive_file_id(gdrive_url)
    if not file_id:
        return "Error: Could not extract file ID from the provided Google Drive URL."

    logger.info(f"Downloading file_id={file_id} ...")

    with tempfile.TemporaryDirectory() as tmpdir:
        video_path = os.path.join(tmpdir, "video.mp4")

        try:
            download_gdrive_file(file_id, video_path)
        except Exception as e:
            return f"Error downloading file from Google Drive: {e}"

        if not os.path.exists(video_path) or os.path.getsize(video_path) == 0:
            return "Error: Downloaded file is empty or missing. Make sure the Google Drive file is publicly accessible."

        logger.info(f"Transcribing with faster-whisper model={model_size} ...")

        try:
            model = WhisperModel(model_size, device="cpu", compute_type="int8")
            segments, info = model.transcribe(video_path, beam_size=5)

            lines = [
                f"Detected language: {info.language} (probability: {info.language_probability:.2f})",
                f"Duration: {info.duration:.1f}s",
                "",
                "=== TRANSCRIPT ===",
                "",
            ]

            for segment in segments:
                start = f"{segment.start:.2f}"
                end = f"{segment.end:.2f}"
                text = segment.text.strip()
                lines.append(f"[{start}s -> {end}s] {text}")

            return "\n".join(lines)

        except Exception as e:
            return f"Error during transcription: {e}"
