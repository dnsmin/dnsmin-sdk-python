from uuid import UUID

from dnsmin.transport import Transport, AsyncTransport
from dnsmin.models.zones.rzone import RZone, CreateRZone, UpdateRZone
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.zones.rzone_records import RZoneRecordsAPI, AsyncRZoneRecordsAPI


class RZonesAPI(BaseAPI):
    """Provides a synchronous API client for managing recursive zone resources."""

    records: RZoneRecordsAPI
    """Provides a synchronous API client for managing record resources."""

    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.records = RZoneRecordsAPI(f"{self._path}/:zone_id/records", transport)

    def list(self) -> list[RZone]:
        data = self._transport.request("GET", self._path)
        return [RZone.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID) -> RZone:
        data = self._transport.request("GET", f"{self._path}/{zone_id}")
        return RZone.model_validate(data)

    def create(self, zone: CreateRZone) -> RZone:
        data = self._transport.request("POST", self._path, json=zone.model_dump())
        return RZone.model_validate(data)

    def update(self, zone: UpdateRZone) -> RZone:
        data = self._transport.request("POST", f"{self._path}/{zone.id}", json=zone.model_dump())
        return RZone.model_validate(data)

    def delete(self, zone_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{zone_id}")


class AsyncRZonesAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing recursive zone resources."""

    records: AsyncRZoneRecordsAPI
    """Provides an asynchronous API client for managing record resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.records = AsyncRZoneRecordsAPI(f"{self._path}/:zone_id/records", transport)

    async def list(self) -> list[RZone]:
        data = await self._transport.request("POST", self._path)
        return [RZone.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID) -> RZone:
        data = await self._transport.request("GET", f"{self._path}/{zone_id}")
        return RZone.model_validate(data)

    async def create(self, zone: CreateRZone) -> RZone:
        data = await self._transport.request("POST", self._path, json=zone.model_dump())
        return RZone.model_validate(data)

    async def update(self, zone: UpdateRZone) -> RZone:
        data = await self._transport.request("POST", f"{self._path}/{zone.id}", json=zone.model_dump())
        return RZone.model_validate(data)

    async def delete(self, zone_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{zone_id}")
