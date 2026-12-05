import pytest

from app.core.config import DEFAULT_JWT_SECRET, Settings


def test_production_configuration_rejects_default_jwt_secret():
    production = Settings(environment="production", jwt_secret=DEFAULT_JWT_SECRET)

    with pytest.raises(ValueError, match="JWT_SECRET"):
        production.validate_runtime_security()


def test_production_configuration_rejects_long_lived_access_tokens():
    production = Settings(
        environment="production",
        jwt_secret="a" * 64,
        access_token_minutes=480,
    )

    with pytest.raises(ValueError, match="ACCESS_TOKEN_MINUTES"):
        production.validate_runtime_security()
