#!/usr/bin/env python3
"""Test different API versions to find the working configuration.

This script attempts to connect to Azure OpenAI using different API versions
to help identify which version works with your deployment.

Usage:
    python scripts/test_api_versions.py
"""

import sys
from pathlib import Path
from urllib.parse import urlparse

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from openai import AzureOpenAI
from src.config import load_azure_config


# Common Azure OpenAI API versions to test
API_VERSIONS_TO_TEST = [
    "2024-12-01-preview",
    "2024-11-20",
    "2024-10-21",
    "2024-08-01-preview",
    "2024-06-01",
    "2024-05-01-preview",
    "2024-04-01-preview",
    "2024-02-15-preview",
    "2023-12-01-preview",
]


def test_api_version(base_endpoint: str, api_key: str, deployment: str, api_version: str) -> bool:
    """Test if a specific API version works.

    Args:
        base_endpoint: Azure OpenAI base endpoint URL
        api_key: Azure OpenAI API key
        deployment: Deployment name
        api_version: API version to test

    Returns:
        True if the connection succeeds, False otherwise
    """
    try:
        client = AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=base_endpoint,
        )

        response = client.chat.completions.create(
            model=deployment,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=5,
            timeout=10,
        )

        return True
    except Exception:
        return False


def main():
    """Test different API versions."""
    print("=" * 60)
    print("Azure OpenAI API Version Tester")
    print("=" * 60)
    print()

    # Load configuration
    try:
        config = load_azure_config()
    except ValueError as e:
        print(f"[ERROR] Configuration error: {e}")
        return 1

    # Parse endpoint to get base URL
    parsed = urlparse(config.endpoint)
    base_endpoint = f"{parsed.scheme}://{parsed.netloc}/"

    print(f"Base Endpoint: {base_endpoint}")
    print(f"Deployment: {config.deployment_name}")
    print(f"Testing {len(API_VERSIONS_TO_TEST)} API versions...")
    print()
    print("-" * 60)

    successful_versions = []
    failed_versions = []

    for api_version in API_VERSIONS_TO_TEST:
        print(f"Testing {api_version}...", end=" ")
        sys.stdout.flush()

        if test_api_version(base_endpoint, config.api_key, config.deployment_name, api_version):
            print("[OK]")
            successful_versions.append(api_version)
        else:
            print("[FAILED]")
            failed_versions.append(api_version)

    print("-" * 60)
    print()

    # Display results
    if successful_versions:
        print(f"[OK] Found {len(successful_versions)} working API version(s):")
        for version in successful_versions:
            print(f"  - {version}")
        print()
        print("Recommendation:")
        print(f"Update your .env file to use: AZURE_OPENAI_API_VERSION={successful_versions[0]}")
        print()
        return 0
    else:
        print("[ERROR] No working API versions found.")
        print()
        print("This might indicate:")
        print("1. The deployment name is incorrect")
        print("2. The API key is invalid")
        print("3. Network connectivity issues")
        print("4. The Azure resource is not properly configured")
        print()
        print("Please verify your Azure OpenAI deployment configuration in Azure Portal.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
