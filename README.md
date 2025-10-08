## Overview

Small collection of helper scripts for prototyping with the OpenAI Videos API
(`sora-2`). The project currently exposes two entry points:

- `app/generate_video.py` submits a prompt to create a new video.
- `app/get_video.py` lists videos, prints their status, and downloads completed
  assets into the `media/` directory.

## Prerequisites

- Python 3.12 or newer
- An OpenAI API key with access to the `sora-2` model
- Optional: [uv](https://github.com/astral-sh/uv) for dependency management

## Setup

1. Install dependencies
   - With uv:
     ```bash
     uv sync
     ```
   - With pip:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     pip install -e .
     ```
2. Copy the example environment file and add your credentials:
   ```bash
   cp .env.example .env
   # then edit .env and set OPENAI_API_KEY=...
   ```
3. (Optional) Activate your virtual environment if you have not already:
   ```bash
   source .venv/bin/activate
   ```

## Usage
1. Go to generate_video.py and input your Prompt

2. Generate a video:
  ```bash
  python app/generate_video.py
  ```
3. Check existing videos and download completed ones:
  ```bash
  python app/get_video.py
  ```

Downloaded media files are stored under `media/`. The scripts expect
`OPENAI_API_KEY` to be set — either through `.env` or as an exported environment
variable before execution.

## Contributing

Secrets such as `.env` are ignored by Git. When contributing, never commit real
API keys; update `.env.example` instead if configuration changes.
