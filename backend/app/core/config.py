from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_JWT_SECRET = "dev-only-change-me-use-32-bytes-minimum-secret"
INSECURE_JWT_SECRETS = {
    DEFAULT_JWT_SECRET,
    "replace-with-at-least-32-random-bytes",
    "local-compose-secret-at-least-32-characters",
}
PRODUCTION_ENVIRONMENTS = {"production", "prod"}


class Settings(BaseModel):
    app_name: str = "BuildTwin Vision"
    api_prefix: str = "/api/v1"
    database_url: str = os.getenv("DATABASE_URL", f"sqlite:///{REPO_ROOT / 'backend' / 'buildtwin.db'}")
    environment: str = os.getenv("ENVIRONMENT", "development").strip().lower()
    jwt_secret: str = os.getenv("JWT_SECRET", DEFAULT_JWT_SECRET)
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = int(os.getenv("ACCESS_TOKEN_MINUTES", "480"))
    media_root: Path = Path(os.getenv("MEDIA_ROOT", str(REPO_ROOT / "sample_data")))
    max_upload_bytes: int = int(os.getenv("MAX_UPLOAD_BYTES", str(100 * 1024 * 1024)))

    def validate_runtime_security(self) -> None:
        """Fail closed for unsafe authentication settings in production."""
        if self.environment not in PRODUCTION_ENVIRONMENTS:
            return
        if self.jwt_secret in INSECURE_JWT_SECRETS or len(self.jwt_secret) < 32:
            raise ValueError("JWT_SECRET must be a unique random value of at least 32 characters in production")
        if not 1 <= self.access_token_minutes <= 60:
            raise ValueError("ACCESS_TOKEN_MINUTES must be between 1 and 60 in production")


settings = Settings()
settings.validate_runtime_security()
