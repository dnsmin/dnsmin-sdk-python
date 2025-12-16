from uuid import UUID

from dnsmin.transport import Transport, AsyncTransport
from dnsmin.models.servers.server import Server, CreateServer, UpdateServer
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.servers.auto_primaries import AutoPrimariesAPI, AsyncAutoPrimariesAPI
from dnsmin.resources.servers.networks import NetworksAPI, AsyncNetworksAPI
from dnsmin.resources.servers.tsig_keys import TSIGKeysAPI, AsyncTSIGKeysAPI
from dnsmin.resources.servers.views import ViewsAPI, AsyncViewsAPI


class ServersAPI(BaseAPI):
    """Provides a synchronous API client for managing server resources."""

    auto_primaries: AutoPrimariesAPI
    """Provides a synchronous API client for managing auto-primary resources."""

    networks: NetworksAPI
    """Provides a synchronous API client for managing network resources."""

    tsig_keys: TSIGKeysAPI
    """Provides a synchronous API client for managing TSIG key resources."""

    views: ViewsAPI
    """Provides a synchronous API client for managing view resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.auto_primaries = AutoPrimariesAPI(f"{self._path}/:server_id/auto-primaries", transport)
        self.networks = NetworksAPI(f"{self._path}/:server_id/networks", transport)
        self.tsig_keys = TSIGKeysAPI(f"{self._path}/:server_id/tsig-keys", transport)
        self.views = ViewsAPI(f"{self._path}/:server_id/views", transport)

    def list(self) -> list[Server]:
        data = self._transport.request("GET", self._path)
        return [Server.model_validate(item) for item in data]

    def get(self, server_id: str | UUID) -> Server:
        data = self._transport.request("GET", f"{self._path}/{server_id}")
        return Server.model_validate(data)

    def create(self, server: CreateServer) -> Server:
        data = self._transport.request("POST", self._path, json=server.model_dump())
        return Server.model_validate(data)

    def update(self, server: UpdateServer) -> Server:
        data = self._transport.request("POST", f"{self._path}/{server.id}", json=server.model_dump())
        return Server.model_validate(data)

    def delete(self, server_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{server_id}")


class AsyncServersAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing server resources."""

    auto_primaries: AsyncAutoPrimariesAPI
    """Provides an asynchronous API client for managing auto-primary resources."""

    networks: AsyncNetworksAPI
    """Provides an asynchronous API client for managing network resources."""

    tsig_keys: AsyncTSIGKeysAPI
    """Provides an asynchronous API client for managing TSIG key resources."""

    views: AsyncViewsAPI
    """Provides an asynchronous API client for managing view resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.auto_primaries = AsyncAutoPrimariesAPI(f"{self._path}/:server_id/auto-primaries", transport)
        self.networks = AsyncNetworksAPI(f"{self._path}/:server_id/networks", transport)
        self.tsig_keys = AsyncTSIGKeysAPI(f"{self._path}/:server_id/tsig-keys", transport)
        self.views = AsyncViewsAPI(f"{self._path}/:server_id/views", transport)

    async def list(self) -> list[Server]:
        data = await self._transport.request("POST", self._path)
        return [Server.model_validate(item) for item in data]

    async def get(self, server_id: str | UUID) -> Server:
        data = await self._transport.request("GET", f"{self._path}/{server_id}")
        return Server.model_validate(data)

    async def create(self, server: CreateServer) -> Server:
        data = await self._transport.request("POST", self._path, json=server.model_dump())
        return Server.model_validate(data)

    async def update(self, server: UpdateServer) -> Server:
        data = await self._transport.request("POST", f"{self._path}/{server.id}", json=server.model_dump())
        return Server.model_validate(data)

    async def delete(self, server_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{server_id}")
