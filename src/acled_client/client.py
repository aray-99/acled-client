"""Minimal OAuth-based client for the ACLED API."""
from __future__ import annotations

import os
import time

import requests

TOKEN_URL = "https://acleddata.com/oauth/token"
READ_URL = "https://acleddata.com/api/acled/read"


class AcledClient:
    """Handles OAuth token acquisition/refresh and reads from the ACLED API.

    Credentials default to the ACLED_USERNAME / ACLED_PASSWORD environment
    variables if not passed explicitly.
    """

    def __init__(self, username: str | None = None, password: str | None = None):
        self.username = username or os.environ["ACLED_USERNAME"]
        self.password = password or os.environ["ACLED_PASSWORD"]
        self._access_token: str | None = None
        self._expires_at: float = 0

    def _authenticate(self) -> None:
        resp = requests.post(
            TOKEN_URL,
            data={
                "username": self.username,
                "password": self.password,
                "grant_type": "password",
                "client_id": "acled",
                "scope": "authenticated",
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            timeout=30,
        )
        resp.raise_for_status()
        token = resp.json()
        self._access_token = token["access_token"]
        # refresh a minute early to avoid edge-of-expiry failures
        self._expires_at = time.time() + token["expires_in"] - 60

    def _token(self) -> str:
        if not self._access_token or time.time() >= self._expires_at:
            self._authenticate()
        return self._access_token

    def read(self, **params) -> dict:
        """Query the /api/acled/read endpoint. Pass ACLED query params as kwargs,

        e.g. client.read(country="Japan", year=2024, limit=10).
        """
        params.setdefault("_format", "json")
        resp = requests.get(
            READ_URL,
            headers={"Authorization": f"Bearer {self._token()}"},
            params=params,
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()
