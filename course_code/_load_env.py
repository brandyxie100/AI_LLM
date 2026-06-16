"""Load project .env for course_code scripts run from any working directory."""

from __future__ import annotations

import os
from pathlib import Path

# AI_LLM repo root (parent of course_code/)
REPO_ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = REPO_ROOT / ".env"


def load_course_env() -> None:
    """Load variables from repo-root .env into os.environ (without overwriting)."""
    if not ENV_FILE.is_file():
        return
    try:
        from dotenv import load_dotenv

        load_dotenv(ENV_FILE, override=False)
        return
    except ImportError:
        pass
    # Fallback when python-dotenv is not installed
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, _, value = stripped.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def require_env(name: str) -> str:
    """Return env var or raise with a helpful message."""
    value = os.environ.get(name, "").strip()
    if value:
        return value
    msg = (
        f"Missing {name}. Add it to {ENV_FILE} or export it in your shell.\n"
        f"Example: export {name}=your-key-here"
    )
    raise RuntimeError(msg)


def normalize_anthropic_base_url(url: str | None = None) -> str:
    """Return Anthropic API base URL without a trailing /v1 segment.

    The official anthropic SDK appends /v1/messages itself. Setting
    ANTHROPIC_BASE_URL to .../v1 causes 404 Not Found errors.
    """
    raw = (url or os.environ.get("ANTHROPIC_BASE_URL") or "https://api.anthropic.com").strip()
    raw = raw.rstrip("/")
    if raw.endswith("/v1"):
        raw = raw[:-3]
    return raw or "https://api.anthropic.com"
