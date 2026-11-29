"""
SyncMind Backend - Core Configuration
"""
import os
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()


class Settings(BaseModel):
    """Application settings loaded from environment."""
    # Gemini API (via Google AI Studio OpenAI-compatible endpoint)
    llm_api_key: str = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("LLM_API_KEY")
        or os.getenv("GOOGLE_API_KEY")
        or ""
    )
    llm_base_url: str = os.getenv(
        "LLM_BASE_URL",
        "https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    llm_model: str = os.getenv("LLM_MODEL", "gemini-3.5-flash-lite")

    # Band AI platform credentials
    band_api_key: str = os.getenv("BAND_API_KEY") or os.getenv("BAND_USER_KEY") or ""
    band_base_url: str = os.getenv("BAND_BASE_URL", "https://app.band.ai")

    # Legacy optional fields kept for backward compatibility
    moss_project_id: str = os.getenv("MOSS_PROJECT_ID", "")
    moss_project_key: str = os.getenv("MOSS_PROJECT_KEY", "")

    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))

    # Compliance retrieval index names (in-process local store)
    regulations_index: str = "regulations"
    transactions_index: str = "transactions"
    violations_index: str = "violations"
    session_history_index: str = "session-history"
    learned_rules_index: str = "learned-rules"

    # Workspace config
    default_workspace: str = "default"


settings = Settings()
