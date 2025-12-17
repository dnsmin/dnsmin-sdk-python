from uuid import UUID

from dnsmin.models.acl.principal import Principal, CreatePrincipal
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class PrincipalsAPI(BaseAPI):

    def list(self) -> list[Principal]:
        data = self._transport.request("GET", self._path)
        return [Principal.model_validate(item) for item in data]

    def get(self, principal_id: str | UUID) -> Principal:
        data = self._transport.request("GET", f"{self._path}/{principal_id}")
        return Principal.model_validate(data)

    def create(self, principal: CreatePrincipal) -> Principal:
        data = self._transport.request("POST", self._path, json=principal.model_dump())
        return Principal.model_validate(data)

    def delete(self, principal_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{principal_id}")


class AsyncPrincipalsAPI(AsyncBaseAPI):

    async def list(self) -> list[Principal]:
        data = await self._transport.request("POST", self._path)
        return [Principal.model_validate(item) for item in data]

    async def get(self, principal_id: str | UUID) -> Principal:
        data = await self._transport.request("GET", f"{self._path}/{principal_id}")
        return Principal.model_validate(data)

    async def create(self, principal: CreatePrincipal) -> Principal:
        data = await self._transport.request("POST", self._path, json=principal.model_dump())
        return Principal.model_validate(data)

    async def delete(self, principal_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{principal_id}")
