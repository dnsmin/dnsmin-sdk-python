from uuid import UUID

from dnsmin.models.servers.network import Network, CreateNetwork, UpdateNetwork
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class NetworksAPI(BaseAPI):

    def list(self, server_id: str | UUID) -> list[Network]:
        data = self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [Network.model_validate(item) for item in data]

    def get(self, server_id: str | UUID, network_id: str | UUID) -> Network:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{network_id}"
        data = self._transport.request("GET", path)
        return Network.model_validate(data)

    def create(self, network: CreateNetwork) -> Network:
        path: str = self._path.replace(':server_id', network.server_id.hex)
        data = self._transport.request("POST", path, json=network.model_dump())
        return Network.model_validate(data)

    def update(self, network: UpdateNetwork) -> Network:
        path: str = f"{self._path.replace(':server_id', network.server_id.hex)}/{network.id}"
        data = self._transport.request("POST", path, json=network.model_dump())
        return Network.model_validate(data)

    def delete(self, server_id: str | UUID, network_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{network_id}"
        self._transport.request("DELETE", path)


class AsyncNetworksAPI(AsyncBaseAPI):

    async def list(self, server_id: str | UUID) -> list[Network]:
        data = await self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [Network.model_validate(item) for item in data]

    async def get(self, server_id: str | UUID, network_id: str | UUID) -> Network:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{network_id}"
        data = await self._transport.request("GET", path)
        return Network.model_validate(data)

    async def create(self, network: CreateNetwork) -> Network:
        path: str = self._path.replace(':server_id', network.server_id.hex)
        data = await self._transport.request("POST", path, json=network.model_dump())
        return Network.model_validate(data)

    async def update(self, network: UpdateNetwork) -> Network:
        path: str = f"{self._path.replace(':server_id', network.server_id.hex)}/{network.id}"
        data = await self._transport.request("POST", path, json=network.model_dump())
        return Network.model_validate(data)

    async def delete(self, server_id: str | UUID, network_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{network_id}"
        await self._transport.request("DELETE", path)
