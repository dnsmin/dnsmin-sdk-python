from dnsmin.transport import Transport, AsyncTransport
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.zones.azones import AZonesAPI, AsyncAZonesAPI
from dnsmin.resources.zones.rzones import RZonesAPI, AsyncRZonesAPI


class ZonesAPI(BaseAPI):
    """Provides a synchronous API client for managing zone resources."""

    authoritative: AZonesAPI
    """Provides a synchronous API client for managing authoritative zone resources."""

    recursive: RZonesAPI
    """Provides a synchronous API client for managing recursive zone resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.authoritative = AZonesAPI(f"{self._path}/authoritative", transport)
        self.recursive = RZonesAPI(f"{self._path}/recursive", transport)


class AsyncZonesAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing zone resources."""

    authoritative: AsyncAZonesAPI
    """Provides an asynchronous API client for managing authoritative zone resources."""

    recursive: AsyncRZonesAPI
    """Provides an asynchronous API client for managing recursive zone resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.authoritative = AsyncAZonesAPI(f"{self._path}/authoritative", transport)
        self.recursive = AsyncRZonesAPI(f"{self._path}/recursive", transport)
