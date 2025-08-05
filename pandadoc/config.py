from pydantic import Field
from pydantic_settings import BaseSettings


class PandaDocConfig(BaseSettings):
    """Configuration for PandaDoc API settings."""

    api_key: str
    base_url: str
    timeout: int

    template_id: str
    content_library_item_id: str
    folder_uuid: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_prefix = "PANDADOC_"


class AppConfig(BaseSettings):
    """Main application configuration."""

    # Application settings
    app_name: str = Field(
        default="Appendix", env="APP_NAME", description="Application name"
    )
    debug: bool = Field(default=False, env="DEBUG", description="Enable debug mode")
    log_level: str = Field(default="INFO", env="LOG_LEVEL", description="Logging level")

    # PandaDoc configuration
    pandadoc: PandaDocConfig = Field(default_factory=PandaDocConfig)


# Global configuration instance
config = AppConfig()


def get_config() -> AppConfig:
    """Get the global configuration instance."""
    return config


def reload_config() -> AppConfig:
    """Reload configuration from environment variables."""
    global config
    config = AppConfig()
    return config
