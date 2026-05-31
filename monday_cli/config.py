"""Configuration management for Monday.com CLI."""
import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".monday-cli"
CONFIG_FILE = CONFIG_DIR / "config.env"


def save_api_token(token: str) -> None:
    """Save the API token to the config file."""
    CONFIG_DIR.mkdir(exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        f.write(f"MONDAY_API_TOKEN={token}\n")


def load_api_token() -> str:
    """Load the API token from the config file."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r") as f:
            for line in f:
                if line.startswith("MONDAY_API_TOKEN="):
                    return line.split("=")[1].strip()
    return ""