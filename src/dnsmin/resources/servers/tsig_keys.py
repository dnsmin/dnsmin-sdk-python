from uuid import UUID

from dnsmin.models.servers.tsig_key import TSIGKey, CreateTSIGKey, UpdateTSIGKey
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class TSIGKeysAPI(BaseAPI):

    def list(self, server_id: str | UUID) -> list[TSIGKey]:
        data = self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [TSIGKey.model_validate(item) for item in data]

    def get(self, server_id: str | UUID, tsig_key_id: str | UUID) -> TSIGKey:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{tsig_key_id}"
        data = self._transport.request("GET", path)
        return TSIGKey.model_validate(data)

    def create(self, tsig_key: CreateTSIGKey) -> TSIGKey:
        path: str = self._path.replace(':server_id', tsig_key.server_id.hex)
        data = self._transport.request("POST", path, json=tsig_key.model_dump())
        return TSIGKey.model_validate(data)

    def update(self, tsig_key: UpdateTSIGKey) -> TSIGKey:
        path: str = f"{self._path.replace(':server_id', tsig_key.server_id.hex)}/{tsig_key.id}"
        data = self._transport.request("POST", path, json=tsig_key.model_dump())
        return TSIGKey.model_validate(data)

    def delete(self, server_id: str | UUID, tsig_key_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{tsig_key_id}"
        self._transport.request("DELETE", path)


class AsyncTSIGKeysAPI(AsyncBaseAPI):

    async def list(self, server_id: str | UUID) -> list[TSIGKey]:
        data = await self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [TSIGKey.model_validate(item) for item in data]

    async def get(self, server_id: str | UUID, tsig_key_id: str | UUID) -> TSIGKey:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{tsig_key_id}"
        data = await self._transport.request("GET", path)
        return TSIGKey.model_validate(data)

    async def create(self, tsig_key: CreateTSIGKey) -> TSIGKey:
        path: str = self._path.replace(':server_id', tsig_key.server_id.hex)
        data = await self._transport.request("POST", path, json=tsig_key.model_dump())
        return TSIGKey.model_validate(data)

    async def update(self, tsig_key: UpdateTSIGKey) -> TSIGKey:
        path: str = f"{self._path.replace(':server_id', tsig_key.server_id.hex)}/{tsig_key.id}"
        data = await self._transport.request("POST", path, json=tsig_key.model_dump())
        return TSIGKey.model_validate(data)

    async def delete(self, server_id: str | UUID, tsig_key_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{tsig_key_id}"
        await self._transport.request("DELETE", path)
