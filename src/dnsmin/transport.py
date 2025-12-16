import time

import httpx

from .config import Config
from .exceptions import (
    APIError,
    BadRequest,
    Unauthorized,
    Forbidden,
    NotFound,
    ValidationError,
    ServerError,
)


class OAuthToken:
    def __init__(self, access_token: str, expires_in: int):
        self.access_token = access_token
        self.expires_at = time.time() + expires_in - 30  # safety buffer

    @property
    def expired(self) -> bool:
        return time.time() >= self.expires_at


class Transport:
    def __init__(self, config: Config):
        self._config = config
        self._token: OAuthToken | None = None

        self._client = httpx.Client(
            base_url=f'{self._config.base_url}/{self._config.version.value}',
            timeout=self._config.timeout,
        )

    def _get_token(self) -> str:
        if self._token is None or self._token.expired:
            response = httpx.post(
                self._config.token_url,
                data={"grant_type": "client_credentials"},
                auth=(self._config.client_id, self._config.client_secret),
                headers={"Accept": "application/json"},
            )

            if response.status_code != 200:
                raise Unauthorized(response.status_code, response.text)

            payload = response.json()
            self._token = OAuthToken(
                access_token=payload["access_token"],
                expires_in=payload.get("expires_in", 3600),
            )

        return self._token.access_token

    def request(self, method: str, path: str, *, json: dict | None = None) -> dict:
        token = self._get_token()

        response = self._client.request(method, path, json=json, headers={"Authorization": f"Bearer {token}"})

        if response.status_code >= 400:
            self._raise_error(response)

        if response.status_code == 204:
            return {}

        return response.json()

    def _raise_error(self, response: httpx.Response) -> None:
        detail = response.text
        status = response.status_code

        match status:
            case 400:
                raise BadRequest(status, detail)
            case 401:
                raise Unauthorized(status, detail)
            case 403:
                raise Forbidden(status, detail)
            case 404:
                raise NotFound(status, detail)
            case 422:
                raise ValidationError(status, detail)
            case status if status >= 500:
                raise ServerError(status, detail)
            case _:
                raise APIError(status, detail)


class AsyncTransport:
    def __init__(self, config: Config):
        self._config = config
        self._token: OAuthToken | None = None

        self._client = httpx.AsyncClient(
            base_url=f'{self._config.base_url}/{self._config.version.value}',
            timeout=config.timeout,
        )

    async def _get_token(self) -> str:
        if self._token is None or self._token.expired:
            response = await httpx.post(
                self._config.token_url,
                data={"grant_type": "client_credentials"},
                auth=(self._config.client_id, self._config.client_secret),
                headers={"Accept": "application/json"},
            )

            if response.status_code != 200:
                raise Unauthorized(response.status_code, response.text)

            payload = response.json()
            self._token = OAuthToken(
                access_token=payload["access_token"],
                expires_in=payload.get("expires_in", 3600),
            )

        return self._token.access_token

    async def request(self, method: str, path: str, *, json: dict | None = None) -> dict:
        token = await self._get_token()

        response = await self._client.request(method, path, json=json, headers={"Authorization": f"Bearer {token}"})

        if response.status_code >= 400:
            self._raise_error(response)

        if response.status_code == 204:
            return {}

        return response.json()

    def _raise_error(self, response: httpx.Response) -> None:
        detail = response.text
        status = response.status_code

        match status:
            case 400:
                raise BadRequest(status, detail)
            case 401:
                raise Unauthorized(status, detail)
            case 403:
                raise Forbidden(status, detail)
            case 404:
                raise NotFound(status, detail)
            case 422:
                raise ValidationError(status, detail)
            case status if status >= 500:
                raise ServerError(status, detail)
            case _:
                raise APIError(status, detail)
