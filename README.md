# transcript-masumi

A Masumi Network AI agent that transcribes videos from Google Drive using [faster-whisper](https://github.com/SYSTRAN/faster-whisper).

## What it does

- Takes a public Google Drive video link as input
- Downloads and transcribes the video using faster-whisper
- Returns a timestamped transcript with start/end seconds for each segment

## Example output

```
Detected language: en (probability: 0.99)
Duration: 120.3s

=== TRANSCRIPT ===

[0.00s -> 3.42s] Hello and welcome to this tutorial.
[3.42s -> 7.81s] Today we're going to cover the basics of Masumi Network.
```

## Deploy on Railway

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template?template=https://github.com/enjojoy/transcript-masumi)

### Environment variables

| Variable | Description |
|----------|-------------|
| `AGENT_IDENTIFIER` | Set after Masumi registration |
| `SELLER_VKEY` | From Masumi Payment Service admin → Wallets |
| `PAYMENT_API_KEY` | From Masumi Payment Service admin → API Keys |
| `PAYMENT_SERVICE_URL` | Your Masumi node URL + `/api/v1` |
| `NETWORK` | `Preprod` or `Mainnet` |

## Local development

```bash
pip install -r requirements.txt
cp .env.example .env
# fill in your .env
python main.py
```

## Input schema

| Field | Required | Description |
|-------|----------|-------------|
| `gdrive_url` | Yes | Public Google Drive video URL |
| `model_size` | No | Whisper model: `tiny`, `base`, `small`, `medium`, `large-v2`, `large-v3` (default: `base`) |

## Built with

- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) — CTranslate2-based Whisper implementation, 4x faster than openai-whisper
- [masumi](https://pypi.org/project/masumi/) — Masumi Network agent framework
- [gdown](https://github.com/wkentaro/gdown) — Google Drive file downloader
