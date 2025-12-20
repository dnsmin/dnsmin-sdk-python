from uuid import UUID

from dnsmin.transport import Transport, AsyncTransport
from dnsmin.models.zones.azone import AZone, CreateAZone, UpdateAZone
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.zones.azone_crypto_keys import AZoneCryptoKeysAPI, AsyncAZoneCryptoKeysAPI
from dnsmin.resources.zones.azone_metadata import AZoneMetadataAPI, AsyncAZoneMetadataAPI
from dnsmin.resources.zones.azone_records import AZoneRecordsAPI, AsyncAZoneRecordsAPI
from dnsmin.resources.zones.azone_servers import AZoneServersAPI, AsyncAZoneServersAPI


class AZonesAPI(BaseAPI):
    """Provides a synchronous API client for managing authoritative zone resources."""

    crypto_keys: AZoneCryptoKeysAPI
    """Provides a synchronous API client for managing crypto key resources."""

    metadata: AZoneMetadataAPI
    """Provides a synchronous API client for managing metadata resources."""

    records: AZoneRecordsAPI
    """Provides a synchronous API client for managing record resources."""

    servers: AZoneServersAPI
    """Provides a synchronous API client for managing server resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.crypto_keys = AZoneCryptoKeysAPI(f"{self._path}/:zone_id/crypto-keys", transport)
        self.metadata = AZoneMetadataAPI(f"{self._path}/:zone_id/metadata", transport)
        self.records = AZoneRecordsAPI(f"{self._path}/:zone_id/records", transport)
        self.server = AZoneServersAPI(f"{self._path}/:zone_id/servers", transport)

    def list(self) -> list[AZone]:
        data = self._transport.request("GET", self._path)
        return [AZone.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID) -> AZone:
        data = self._transport.request("GET", f"{self._path}/{zone_id}")
        return AZone.model_validate(data)

    def create(self, zone: CreateAZone) -> AZone:
        data = self._transport.request("POST", self._path, json=zone.model_dump())
        return AZone.model_validate(data)

    def update(self, zone: UpdateAZone) -> AZone:
        data = self._transport.request("POST", f"{self._path}/{zone.id}", json=zone.model_dump())
        return AZone.model_validate(data)

    def delete(self, zone_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{zone_id}")


class AsyncAZonesAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing authoritative zone resources."""

    crypto_keys: AsyncAZoneCryptoKeysAPI
    """Provides an asynchronous API client for managing crypto key resources."""

    metadata: AsyncAZoneMetadataAPI
    """Provides an asynchronous API client for managing metadata resources."""

    records: AsyncAZoneRecordsAPI
    """Provides an asynchronous API client for managing record resources."""

    servers: AsyncAZoneServersAPI
    """Provides an asynchronous API client for managing server resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.crypto_keys = AsyncAZoneCryptoKeysAPI(f"{self._path}/:zone_id/crypto-keys", transport)
        self.metadata = AsyncAZoneMetadataAPI(f"{self._path}/:zone_id/metadata", transport)
        self.records = AsyncAZoneRecordsAPI(f"{self._path}/:zone_id/records", transport)
        self.servers = AsyncAZoneServersAPI(f"{self._path}/:zone_id/servers", transport)

    async def list(self) -> list[AZone]:
        data = await self._transport.request("POST", self._path)
        return [AZone.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID) -> AZone:
        data = await self._transport.request("GET", f"{self._path}/{zone_id}")
        return AZone.model_validate(data)

    async def create(self, zone: CreateAZone) -> AZone:
        data = await self._transport.request("POST", self._path, json=zone.model_dump())
        return AZone.model_validate(data)

    async def update(self, zone: UpdateAZone) -> AZone:
        data = await self._transport.request("POST", f"{self._path}/{zone.id}", json=zone.model_dump())
        return AZone.model_validate(data)

    async def delete(self, zone_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{zone_id}")
