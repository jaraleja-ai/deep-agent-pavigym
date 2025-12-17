"""Configuration module for Azure OpenAI and other services."""

from .azure_config import AzureOpenAIConfig, load_azure_config

__all__ = ["AzureOpenAIConfig", "load_azure_config"]
