#!/usr/bin/env python3
from dotenv import load_dotenv
load_dotenv()

from masumi import run
from agent import process_job

INPUT_SCHEMA = {
    "input_data": [
        {
            "id": "gdrive_url",
            "type": "string",
            "name": "Google Drive Video URL",
            "description": "Public Google Drive link to the video file (e.g. https://drive.google.com/file/d/FILE_ID/view)"
        },
        {
            "id": "model_size",
            "type": "string",
            "name": "Whisper Model Size (optional)",
            "description": "Whisper model size: tiny, base, small, medium, large-v2, large-v3. Default: base",
            "validations": [{"validation": "optional", "value": "true"}]
        }
    ]
}

if __name__ == "__main__":
    run(
        start_job_handler=process_job,
        input_schema_handler=INPUT_SCHEMA
    )
