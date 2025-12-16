from ..transport import Transport, AsyncTransport


class BaseAPI:
    """Provides an abstract class for synchronous resource APIs."""

    _path: str
    """Defines the base path for the API resource."""

    _transport: Transport
    """Stores a reference to the synchronous transport class instance."""

    def __init__(self, path: str, transport: Transport):
        self._path = path
        self._transport = transport


class AsyncBaseAPI:
    """Provides an abstract class for asynchronous resource APIs."""

    _path: str
    """Defines the base path for the API resource."""

    _transport: AsyncTransport
    """Stores a reference to the asynchronous transport class instance."""

    def __init__(self, path: str, transport: AsyncTransport):
        self._path = path
        self._transport = transport
