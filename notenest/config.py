import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    env: str
    app_name: str = "NoteNest"


@lru_cache
def get_settings() -> Settings:
    env = os.getenv("NOTENEST_ENV")
    if not env:
        raise RuntimeError(
            "NOTENEST_ENV is not set. Copy .env.example to .env (see INSTALL.md)."
        )
    return Settings(env=env, app_name=os.getenv("NOTENEST_APP_NAME", "NoteNest"))
