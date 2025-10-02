import httpx
from typing import Optional
from .errors import RateLimitError, AuthError, ServerError, BadRequestError

def map_status(status: int):
    if status == 401 or status == 403:
        raise AuthError("Authentication/authorization failed.")
    if status == 429:
        raise RateLimitError("Rate limit exceeded.")
    if 400 <= status < 500:
        raise BadRequestError(f"Bad request ({status}).")
    if 500 <= status < 600:
        raise ServerError(f"Server error ({status}).")

class HttpClient:
    def __init__(self, timeout_s: float, user_agent: str):
        self._client = httpx.Client(timeout=timeout_s, headers={"User-Agent": user_agent})

    def get(self, url: str, headers=None, params=None):
        r = self._client.get(url, headers=headers, params=params)
        if r.status_code != 200:
            map_status(r.status_code)
        return r.json()

    def post(self, url: str, headers=None, json=None, params=None):
        r = self._client.post(url, headers=headers, json=json, params=params)
        if r.status_code != 200:
            map_status(r.status_code)
        return r.json()

    def close(self):
        self._client.close()
