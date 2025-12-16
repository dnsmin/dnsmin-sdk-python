from dnsmin.transport import Transport, AsyncTransport
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.auth.clients import ClientsAPI, AsyncClientsAPI
from dnsmin.resources.auth.sessions import SessionsAPI, AsyncSessionsAPI
from dnsmin.resources.auth.users import UsersAPI, AsyncUsersAPI


class AuthAPI(BaseAPI):
    """Provides a synchronous API client for managing authentication resources."""

    clients: ClientsAPI
    """Provides a synchronous API client for managing client resources."""

    sessions: SessionsAPI
    """Provides a synchronous API client for managing session resources."""

    users: UsersAPI
    """Provides a synchronous API client for managing user resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.clients = ClientsAPI(f"{self._path}/clients", transport)
        self.sessions = SessionsAPI(f"{self._path}/sessions", transport)
        self.users = UsersAPI(f"{self._path}/users", transport)


class AsyncAuthAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing authentication resources."""

    clients: AsyncClientsAPI
    """Provides an asynchronous API client for managing client resources."""

    sessions: AsyncSessionsAPI
    """Provides an asynchronous API client for managing session resources."""

    users: AsyncUsersAPI
    """Provides an asynchronous API client for managing user resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.clients = AsyncClientsAPI(f"{self._path}/clients", transport)
        self.sessions = AsyncSessionsAPI(f"{self._path}/sessions", transport)
        self.users = AsyncUsersAPI(f"{self._path}/users", transport)
