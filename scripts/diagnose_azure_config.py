#!/usr/bin/env python3
"""Diagnostic script for Azure OpenAI configuration.

This script helps diagnose connection issues with Azure OpenAI by testing
different endpoint configurations and providing detailed error information.

Usage:
    python scripts/diagnose_azure_config.py
"""

import sys
from pathlib import Path
from urllib.parse import urlparse

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.config import load_azure_config


def main():
    """Run Azure OpenAI configuration diagnostics."""
    print("=" * 60)
    print("Azure OpenAI Configuration Diagnostics")
    print("=" * 60)
    print()

    # Load configuration
    print("Step 1: Loading configuration from .env file...")
    try:
        config = load_azure_config()
        print("[OK] Configuration loaded successfully")
        print()
    except ValueError as e:
        print(f"[ERROR] Configuration error: {e}")
        return 1

    # Display configuration details
    print("Step 2: Configuration details")
    print("-" * 60)
    print(f"Full Endpoint: {config.endpoint}")
    print(f"Deployment Name: {config.deployment_name}")
    print(f"API Version: {config.api_version}")
    print(f"API Key (masked): {config.masked_api_key}")
    print()

    # Parse endpoint
    print("Step 3: Parsing endpoint URL")
    print("-" * 60)
    parsed = urlparse(config.endpoint)
    print(f"Scheme: {parsed.scheme}")
    print(f"Netloc (hostname): {parsed.netloc}")
    print(f"Path: {parsed.path}")
    print(f"Query: {parsed.query}")
    print()

    # Determine correct base endpoint
    base_endpoint = f"{parsed.scheme}://{parsed.netloc}/"
    print(f"Base endpoint for SDK: {base_endpoint}")
    print()

    # Test connection with detailed error handling
    print("Step 4: Testing connection to Azure OpenAI")
    print("-" * 60)

    try:
        from openai import AzureOpenAI

        print(f"Creating AzureOpenAI client with:")
        print(f"  azure_endpoint: {base_endpoint}")
        print(f"  api_version: {config.api_version}")
        print(f"  deployment: {config.deployment_name}")
        print()

        client = AzureOpenAI(
            api_key=config.api_key,
            api_version=config.api_version,
            azure_endpoint=base_endpoint,
        )

        print("Sending test request...")
        response = client.chat.completions.create(
            model=config.deployment_name,
            messages=[
                {"role": "user", "content": "Say 'Hello'"}
            ],
            max_tokens=10,
        )

        print("[OK] Connection successful!")
        print(f"Model: {response.model}")
        print(f"Response: {response.choices[0].message.content}")
        print()
        return 0

    except Exception as e:
        print(f"[ERROR] Connection failed: {e}")
        print()
        print("Troubleshooting tips:")
        print("1. Verify the deployment name matches your Azure OpenAI resource")
        print("2. Check that the API key is correct and not expired")
        print("3. Ensure the API version is supported by your deployment")
        print("4. Verify your IP is not blocked by Azure firewall rules")
        print()

        # Suggest corrected endpoint format
        if "/openai/deployments/" in config.endpoint:
            print("Note: Your AZURE_OPENAI_ENDPOINT contains the full path.")
            print("Consider updating .env to use just the base URL:")
            print(f"  AZURE_OPENAI_ENDPOINT={base_endpoint}")
            print()

        return 1


if __name__ == "__main__":
    sys.exit(main())
