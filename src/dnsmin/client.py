from dnsmin.config import Config
from dnsmin.transport import Transport, AsyncTransport
from dnsmin.enums import ApiVersionEnum
from dnsmin.resources.acl import AclAPI, AsyncAclAPI
from dnsmin.resources.auth import AuthAPI, AsyncAuthAPI
from dnsmin.resources.servers import ServersAPI, AsyncServersAPI
from dnsmin.resources.system import SystemAPI, AsyncSystemAPI
from dnsmin.resources.tasks import TasksAPI, AsyncTasksAPI
from dnsmin.resources.tenants import TenantsAPI, AsyncTenantsAPI
from dnsmin.resources.zones import ZonesAPI, AsyncZonesAPI


class ApiClient:
    """Provides a synchronous client for the DNSMin API."""

    acl: AclAPI
    """Provides a synchronous API client for managing ACL resources."""

    auth: AuthAPI
    """Provides a synchronous API client for managing authentication resources."""

    servers: ServersAPI
    """Provides a synchronous API client for managing server resources."""

    system: SystemAPI
    """Provides a synchronous API client for managing system resources."""

    tasks: TasksAPI
    """Provides a synchronous API client for managing task resources."""

    tenants: TenantsAPI
    """Provides a synchronous API client for managing tenant resources."""

    zones: ZonesAPI
    """Provides a synchronous API client for managing zone resources."""

    def __init__(self, *, base_url: str, token_url: str, client_id: str, client_secret: str,
                 timeout: int | None = Config.timeout, version: ApiVersionEnum = ApiVersionEnum.v1) -> None:
        config = Config(
            base_url=base_url,
            token_url=token_url,
            client_id=client_id,
            client_secret=client_secret,
            timeout=timeout,
            version=version,
        )

        transport = Transport(config)

        self.acl = AclAPI("/acl", transport)
        self.auth = AuthAPI("/auth", transport)
        self.servers = ServersAPI("/servers", transport)
        self.system = SystemAPI("/system", transport)
        self.tasks = TasksAPI("/tasks", transport)
        self.tenants = TenantsAPI("/tenants", transport)
        self.zones = ZonesAPI("/zones", transport)


class AsyncApiClient:
    """Provides an asynchronous client for the DNSMin API."""

    acl: AsyncAclAPI
    """Provides an asynchronous API client for managing ACL resources."""

    auth: AsyncAuthAPI
    """Provides an asynchronous API client for managing authentication resources."""

    servers: AsyncServersAPI
    """Provides an asynchronous API client for managing server resources."""

    system: AsyncSystemAPI
    """Provides an asynchronous API client for managing system resources."""

    tasks: AsyncTasksAPI
    """Provides an asynchronous API client for managing task resources."""

    tenants: AsyncTenantsAPI
    """Provides an asynchronous API client for managing tenant resources."""

    zones: AsyncZonesAPI
    """Provides an asynchronous API client for managing zone resources."""

    def __init__(self, *, base_url: str, token_url: str, client_id: str, client_secret: str,
                 timeout: int = Config.timeout, version: ApiVersionEnum = ApiVersionEnum.v1) -> None:
        config = Config(
            base_url=base_url,
            token_url=token_url,
            client_id=client_id,
            client_secret=client_secret,
            timeout=timeout,
            version=version,
        )

        transport = AsyncTransport(config)

        self.acl = AsyncAclAPI("/acl", transport)
        self.auth = AsyncAuthAPI("/auth", transport)
        self.servers = AsyncServersAPI("/servers", transport)
        self.system = AsyncSystemAPI("/system", transport)
        self.tasks = AsyncTasksAPI("/tasks", transport)
        self.tenants = AsyncTenantsAPI("/tenants", transport)
        self.zones = AsyncZonesAPI("/zones", transport)
