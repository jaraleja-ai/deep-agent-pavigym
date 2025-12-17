"""Tests for Azure OpenAI connection and health checks.

Run these tests with: pytest tests/test_azure_connection.py -v
"""

import pytest

from src.config import load_azure_config, AzureOpenAIConfig
from src.utils import check_azure_model_health


class TestAzureConfig:
    """Test cases for Azure configuration loading."""

    def test_load_azure_config(self):
        """Test that Azure configuration loads successfully."""
        config = load_azure_config()

        assert config is not None
        assert isinstance(config, AzureOpenAIConfig)
        assert config.endpoint
        assert config.api_key
        assert config.deployment_name
        assert config.api_version

    def test_masked_api_key(self):
        """Test that API key masking works correctly."""
        config = load_azure_config()
        masked = config.masked_api_key

        # Should not contain the full API key
        assert masked != config.api_key
        # Should contain masking indicators
        assert "..." in masked or "***" in masked

    def test_config_validation(self):
        """Test that configuration validation catches missing values."""
        with pytest.raises(ValueError):
            AzureOpenAIConfig(
                endpoint="",
                api_key="test",
                deployment_name="test",
                api_version="test",
            )


class TestAzureHealthCheck:
    """Test cases for Azure OpenAI health checks."""

    def test_health_check_success(self):
        """Test that health check succeeds with valid configuration."""
        config = load_azure_config()
        result = check_azure_model_health(config)

        assert result is not None
        assert result.success is True
        assert result.response_time_ms > 0
        assert result.model is not None
        assert result.response_text is not None
        assert result.error_message is None

    def test_health_check_with_custom_message(self):
        """Test health check with a custom test message."""
        config = load_azure_config()
        custom_message = "Respond with exactly: 'Test successful'"

        result = check_azure_model_health(config, test_message=custom_message)

        assert result.success is True
        assert result.response_text is not None
        # Response should be related to our custom message
        assert len(result.response_text) > 0

    def test_health_check_result_string_representation(self):
        """Test that health check result has readable string representation."""
        config = load_azure_config()
        result = check_azure_model_health(config)

        result_str = str(result)

        assert isinstance(result_str, str)
        assert len(result_str) > 0

        if result.success:
            assert "PASSED" in result_str
            assert "Model:" in result_str
            assert "Response time:" in result_str
        else:
            assert "FAILED" in result_str
            assert "Error:" in result_str
