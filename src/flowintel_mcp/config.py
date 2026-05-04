"""Configuration for FlowIntel MCP server."""

import os


def get_flowintel_url() -> str:
    url = os.environ.get("FLOWINTEL_URL", "")
    if not url:
        raise ValueError(
            "FLOWINTEL_URL environment variable is required"
        )
    return url.rstrip("/")


def get_flowintel_api_key() -> str:
    key = os.environ.get("FLOWINTEL_API_KEY", "")
    if not key:
        raise ValueError(
            "FLOWINTEL_API_KEY environment variable is required"
        )
    return key
