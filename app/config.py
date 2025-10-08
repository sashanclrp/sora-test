from __future__ import annotations

import os
from pathlib import Path


def load_env_file(path: Path | None = None) -> None:
    """Load key=value pairs from a .env file into the process environment."""

    env_path = path or Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return

    with env_path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


def require_env(name: str) -> str:
    """Return the value for ``name`` or raise a helpful error if missing."""

    load_env_file()
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing environment variable '{name}'. "
            "Create a .env file or export the value before running the scripts."
        )
    return value


OPENAI_API_KEY = require_env("OPENAI_API_KEY")
