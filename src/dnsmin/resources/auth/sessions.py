from uuid import UUID

from dnsmin.models.auth.session import Session
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class SessionsAPI(BaseAPI):

    def list(self) -> list[Session]:
        data = self._transport.request("GET", self._path)
        return [Session.model_validate(item) for item in data]

    def get(self, session_id: str | UUID) -> Session:
        data = self._transport.request("GET", f"{self._path}/{session_id}")
        return Session.model_validate(data)

    def delete(self, session_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{session_id}")


class AsyncSessionsAPI(AsyncBaseAPI):

    async def list(self) -> list[Session]:
        data = await self._transport.request("POST", self._path)
        return [Session.model_validate(item) for item in data]

    async def get(self, session_id: str | UUID) -> Session:
        data = await self._transport.request("GET", f"{self._path}/{session_id}")
        return Session.model_validate(data)

    async def delete(self, session_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{session_id}")
