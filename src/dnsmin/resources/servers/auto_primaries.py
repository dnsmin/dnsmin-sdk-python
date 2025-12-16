from uuid import UUID

from dnsmin.models.servers.auto_primary import AutoPrimary, CreateAutoPrimary, UpdateAutoPrimary
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class AutoPrimariesAPI(BaseAPI):

    def list(self, server_id: str | UUID) -> list[AutoPrimary]:
        data = self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [AutoPrimary.model_validate(item) for item in data]

    def get(self, server_id: str | UUID, auto_primary_id: str | UUID) -> AutoPrimary:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{auto_primary_id}"
        data = self._transport.request("GET", path)
        return AutoPrimary.model_validate(data)

    def create(self, auto_primary: CreateAutoPrimary) -> AutoPrimary:
        path: str = self._path.replace(':server_id', auto_primary.server_id.hex)
        data = self._transport.request("POST", path, json=auto_primary.model_dump())
        return AutoPrimary.model_validate(data)

    def update(self, auto_primary: UpdateAutoPrimary) -> AutoPrimary:
        path: str = f"{self._path.replace(':server_id', auto_primary.server_id.hex)}/{auto_primary.id}"
        data = self._transport.request("POST", path, json=auto_primary.model_dump())
        return AutoPrimary.model_validate(data)

    def delete(self, server_id: str | UUID, auto_primary_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{auto_primary_id}"
        self._transport.request("DELETE", path)


class AsyncAutoPrimariesAPI(AsyncBaseAPI):

    async def list(self, server_id: str | UUID) -> list[AutoPrimary]:
        data = await self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [AutoPrimary.model_validate(item) for item in data]

    async def get(self, server_id: str | UUID, auto_primary_id: str | UUID) -> AutoPrimary:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{auto_primary_id}"
        data = await self._transport.request("GET", path)
        return AutoPrimary.model_validate(data)

    async def create(self, auto_primary: CreateAutoPrimary) -> AutoPrimary:
        path: str = self._path.replace(':server_id', auto_primary.server_id.hex)
        data = await self._transport.request("POST", path, json=auto_primary.model_dump())
        return AutoPrimary.model_validate(data)

    async def update(self, auto_primary: UpdateAutoPrimary) -> AutoPrimary:
        path: str = f"{self._path.replace(':server_id', auto_primary.server_id.hex)}/{auto_primary.id}"
        data = await self._transport.request("POST", path, json=auto_primary.model_dump())
        return AutoPrimary.model_validate(data)

    async def delete(self, server_id: str | UUID, auto_primary_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{auto_primary_id}"
        await self._transport.request("DELETE", path)
