"""Azure OpenAI configuration module.

This module handles loading and validating Azure OpenAI configuration
from environment variables.
"""

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv


@dataclass
class AzureOpenAIConfig:
    """Azure OpenAI configuration settings."""

    endpoint: str
    api_key: str
    deployment_name: str
    api_version: str

    def __post_init__(self):
        """Validate configuration after initialization."""
        if not self.endpoint:
            raise ValueError("AZURE_OPENAI_ENDPOINT is required")
        if not self.api_key:
            raise ValueError("AZURE_OPENAI_API_KEY is required")
        if not self.deployment_name:
            raise ValueError("AZURE_OPENAI_DEPLOYMENT_NAME is required")
        if not self.api_version:
            raise ValueError("AZURE_OPENAI_API_VERSION is required")

    @property
    def masked_api_key(self) -> str:
        """Return a masked version of the API key for safe logging."""
        if len(self.api_key) <= 8:
            return "***"
        return f"{self.api_key[:4]}...{self.api_key[-4:]}"


def load_azure_config(env_path: Optional[str] = None) -> AzureOpenAIConfig:
    """Load Azure OpenAI configuration from environment variables.

    Args:
        env_path: Optional path to .env file. If not provided, will search
                 for .env in current directory and parent directories.

    Returns:
        AzureOpenAIConfig instance with loaded configuration.

    Raises:
        ValueError: If required environment variables are missing.
    """
    # Load environment variables from .env file
    load_dotenv(env_path)

    # Extract configuration from environment
    config = AzureOpenAIConfig(
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
        api_key=os.getenv("AZURE_OPENAI_API_KEY", ""),
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", ""),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", ""),
    )

    return config
