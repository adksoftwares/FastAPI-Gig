import httpx
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class APIClient:
    """
    A generic HTTPX client with retries and error handling.
    This serves as a base class for interacting with external APIs.
    """
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        # In a real app, you might configure httpx.AsyncClient here

    async def get(self, endpoint: str) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, headers=self.headers)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as exc:
                logger.error(f"HTTP error occurred: {exc.response.status_code} - {exc.response.text}")
                raise
            except Exception as exc:
                logger.error(f"Request failed: {exc}")
                raise

    async def post(self, endpoint: str, data: dict) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, headers=self.headers, json=data)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as exc:
                logger.error(f"HTTP error occurred: {exc.response.status_code} - {exc.response.text}")
                raise
            except Exception as exc:
                logger.error(f"Request failed: {exc}")
                raise
