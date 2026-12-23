import os
from dataclasses import dataclass, field
from os import path
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=ROOT_DIR / ".env")

@dataclass(frozen=True)
class Settings:
    llm_provider : str = field(default_factory = lambda: os.getenv("LLM_PROVIDER", "google_genai").strip())
    llm_model : str = field (default_factory = lambda : os.getenv("LLM_MODEL","gemini-2.5-flash").strip())
    llm_temperature : float = field(default_factory = lambda : os.getenv("LLM_TEMPERATURE", 0.7).strip())
    llm_timeout : int = field(default_factory = lambda : os.getenv("LLM_TIMEOUT", 60).strip())
    llm_max_retires : int = field(default_factory = lambda : os.getenv("LLM_MAX_RETRIES", 3).strip())

    #API keys
    google_api_key : str = field(default_factory = lambda : os.getenv("GOOGLE_API_KEY", "").strip())
    openai_api_key : str = field(default_factory = lambda : os.getenv("OPENAI_API_KEY", "").strip())
    groq_api_key : str = field(default_factory = lambda : os.getenv("GROQ_API_KEY", "").strip())

    
    def get_api_key(self, provider: str | None = None) -> str | None:
        """Return the API key for the active provider and fail fast if missing."""
        target = provider or self.llm_provider
        key_map = {
            "google_genai": self.google_api_key,
            "openai": self.openai_api_key,
            "groq": self.groq_api_key,
            "ollama": None,  # Local Ollama 
        }

        if target not in key_map:
            supported = ", ".join(key_map.keys())
            raise ValueError(
                f"Unsupported LLM_PROVIDER '{target}'. Supported: {supported}"
            )

        api_key = key_map[target]
        if target != "ollama" and not api_key:
            raise ValueError(
                f"Missing API key for provider '{target}'. Add it to your .env file."
            )

        return api_key

settings = Settings()


