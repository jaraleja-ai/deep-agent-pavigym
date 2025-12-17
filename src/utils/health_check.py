"""Health check utilities for Azure OpenAI model verification.

This module provides functionality to verify that the Azure OpenAI deployment
is accessible and responding correctly.
"""

import time
from dataclasses import dataclass
from typing import Optional

from openai import AzureOpenAI
from openai.types.chat import ChatCompletion

from src.config import AzureOpenAIConfig


@dataclass
class AzureHealthCheckResult:
    """Result of an Azure OpenAI health check."""

    success: bool
    response_time_ms: float
    model: Optional[str] = None
    response_text: Optional[str] = None
    error_message: Optional[str] = None

    def __str__(self) -> str:
        """String representation of the health check result."""
        if self.success:
            return (
                f"[OK] Health check PASSED\n"
                f"  Model: {self.model}\n"
                f"  Response time: {self.response_time_ms:.2f}ms\n"
                f"  Response: {self.response_text}"
            )
        else:
            return f"[ERROR] Health check FAILED\n  Error: {self.error_message}"


def check_azure_model_health(
    config: AzureOpenAIConfig,
    test_message: str = "Hello, respond with 'OK' if you can read this.",
    timeout: int = 30,
) -> AzureHealthCheckResult:
    """Check the health of the Azure OpenAI model deployment.

    Args:
        config: Azure OpenAI configuration.
        test_message: Message to send to the model for testing.
        timeout: Request timeout in seconds.

    Returns:
        AzureHealthCheckResult with the outcome of the health check.
    """
    start_time = time.time()

    try:
        # Extract base endpoint URL (remove path and query parameters)
        # The endpoint might be a full URL like:
        # https://xxx.cognitiveservices.azure.com/openai/deployments/xxx/chat/completions?api-version=xxx
        # We need just: https://xxx.cognitiveservices.azure.com/
        from urllib.parse import urlparse

        parsed_url = urlparse(config.endpoint)
        base_endpoint = f"{parsed_url.scheme}://{parsed_url.netloc}/"

        # Initialize Azure OpenAI client
        client = AzureOpenAI(
            api_key=config.api_key,
            api_version=config.api_version,
            azure_endpoint=base_endpoint,
        )

        # Send a simple completion request
        response: ChatCompletion = client.chat.completions.create(
            model=config.deployment_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant. Respond concisely.",
                },
                {"role": "user", "content": test_message},
            ],
            max_tokens=50,
            temperature=0.3,
            timeout=timeout,
        )

        # Calculate response time
        response_time_ms = (time.time() - start_time) * 1000

        # Extract response details
        model = response.model
        response_text = response.choices[0].message.content

        return AzureHealthCheckResult(
            success=True,
            response_time_ms=response_time_ms,
            model=model,
            response_text=response_text,
        )

    except Exception as e:
        # Calculate response time even for failures
        response_time_ms = (time.time() - start_time) * 1000

        return AzureHealthCheckResult(
            success=False,
            response_time_ms=response_time_ms,
            error_message=str(e),
        )
