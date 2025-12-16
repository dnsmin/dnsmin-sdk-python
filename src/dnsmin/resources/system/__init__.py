from dnsmin.transport import Transport, AsyncTransport
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.system.stopgap_domains import StopgapDomainsAPI, AsyncStopgapDomainsAPI
from dnsmin.resources.system.timezones import TimezonesAPI, AsyncTimezonesAPI


class SystemAPI(BaseAPI):
    """Provides a synchronous API client for managing system resources."""

    stopgap_domains: StopgapDomainsAPI
    """Provides a synchronous API client for managing stopgap domain resources."""

    timezones: TimezonesAPI
    """Provides a synchronous API client for managing timezone resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.stopgap_domains = StopgapDomainsAPI(f"{self._path}/stopgap-domains", transport)
        self.timezones = TimezonesAPI(f"{self._path}/timezones", transport)


class AsyncSystemAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing system resources."""

    stopgap_domains: AsyncStopgapDomainsAPI
    """Provides an asynchronous API client for managing stopgap domain resources."""

    timezones: AsyncTimezonesAPI
    """Provides an asynchronous API client for managing timezone resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.stopgap_domains = AsyncStopgapDomainsAPI(f"{self._path}/stopgap-domains", transport)
        self.timezones = AsyncTimezonesAPI(f"{self._path}/timezones", transport)
