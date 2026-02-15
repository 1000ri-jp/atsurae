"""Configuration for atsurae MCP Server."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AtsuraeConfig:
    """Server configuration loaded from environment variables."""

    api_url: str
    api_key: str | None

    @property
    def headers(self) -> dict[str, str]:
        """HTTP headers for API requests."""
        headers: dict[str, str] = {
            "Content-Type": "application/json",
            "User-Agent": "atsurae-mcp/0.1.0",
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers


def get_config() -> AtsuraeConfig:
    """Load configuration from environment variables.

    Environment variables:
        ATSURAE_API_URL: Base URL for the atsurae API (default: https://api.atsurae.ai)
        ATSURAE_API_KEY: API key for authentication (optional during development)
    """
    return AtsuraeConfig(
        api_url=os.environ.get("ATSURAE_API_URL", "https://api.atsurae.ai").rstrip("/"),
        api_key=os.environ.get("ATSURAE_API_KEY"),
    )
