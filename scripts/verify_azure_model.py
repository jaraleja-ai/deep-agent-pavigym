#!/usr/bin/env python3
"""Script to verify Azure OpenAI model deployment.

This script performs a health check on the configured Azure OpenAI deployment
to ensure it's accessible and responding correctly.

Usage:
    python scripts/verify_azure_model.py
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.config import load_azure_config
from src.utils import check_azure_model_health


def main():
    """Run the Azure OpenAI model verification."""
    print("=" * 60)
    print("Azure OpenAI Model Verification")
    print("=" * 60)
    print()

    # Load configuration
    print("Loading configuration from .env file...")
    try:
        config = load_azure_config()
        print("[OK] Configuration loaded successfully")
        print(f"  Endpoint: {config.endpoint}")
        print(f"  Deployment: {config.deployment_name}")
        print(f"  API Version: {config.api_version}")
        print(f"  API Key: {config.masked_api_key}")
        print()
    except ValueError as e:
        print(f"[ERROR] Configuration error: {e}")
        print("\nPlease ensure your .env file contains all required variables:")
        print("  - AZURE_OPENAI_ENDPOINT")
        print("  - AZURE_OPENAI_API_KEY")
        print("  - AZURE_OPENAI_DEPLOYMENT_NAME")
        print("  - AZURE_OPENAI_API_VERSION")
        return 1

    # Perform health check
    print("Performing health check...")
    print("Sending test message to the model...")
    print()

    result = check_azure_model_health(
        config,
        test_message="Hello! Please respond with a brief greeting to confirm you're working.",
    )

    # Display results
    print("-" * 60)
    print(result)
    print("-" * 60)
    print()

    if result.success:
        print("[OK] All checks passed! Your Azure OpenAI model is working correctly.")
        return 0
    else:
        print("[ERROR] Health check failed. Please verify your configuration and network connectivity.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
