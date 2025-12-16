from uuid import UUID

from dnsmin.models.system.stopgap_domain import StopgapDomain, CreateStopgapDomain, UpdateStopgapDomain
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class StopgapDomainsAPI(BaseAPI):

    def list(self) -> list[StopgapDomain]:
        data = self._transport.request("GET", self._path)
        return [StopgapDomain.model_validate(item) for item in data]

    def get(self, stopgap_domain_id: str | UUID) -> StopgapDomain:
        data = self._transport.request("GET", f"{self._path}/{stopgap_domain_id}")
        return StopgapDomain.model_validate(data)

    def create(self, stopgap_domain: CreateStopgapDomain) -> StopgapDomain:
        data = self._transport.request("POST", self._path, json=stopgap_domain.model_dump())
        return StopgapDomain.model_validate(data)

    def update(self, stopgap_domain: UpdateStopgapDomain) -> StopgapDomain:
        data = self._transport.request("POST", f"{self._path}/{stopgap_domain.id}", json=stopgap_domain.model_dump())
        return StopgapDomain.model_validate(data)

    def delete(self, stopgap_domain_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{stopgap_domain_id}")


class AsyncStopgapDomainsAPI(AsyncBaseAPI):

    async def list(self) -> list[StopgapDomain]:
        data = await self._transport.request("POST", self._path)
        return [StopgapDomain.model_validate(item) for item in data]

    async def get(self, stopgap_domain_id: str | UUID) -> StopgapDomain:
        data = await self._transport.request("GET", f"{self._path}/{stopgap_domain_id}")
        return StopgapDomain.model_validate(data)

    async def create(self, stopgap_domain: CreateStopgapDomain) -> StopgapDomain:
        data = await self._transport.request("POST", self._path, json=stopgap_domain.model_dump())
        return StopgapDomain.model_validate(data)

    async def update(self, stopgap_domain: UpdateStopgapDomain) -> StopgapDomain:
        data = await self._transport.request("POST", f"{self._path}/{stopgap_domain.id}", json=stopgap_domain.model_dump())
        return StopgapDomain.model_validate(data)

    async def delete(self, stopgap_domain_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{stopgap_domain_id}")
