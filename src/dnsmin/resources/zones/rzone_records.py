from uuid import UUID

from dnsmin.models.zones.rzone_record import RZoneRecord, CreateRZoneRecord, UpdateRZoneRecord
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class RZoneRecordsAPI(BaseAPI):

    def list(self, zone_id: str | UUID) -> list[RZoneRecord]:
        data = self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [RZoneRecord.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID, record_id: str | UUID) -> RZoneRecord:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        data = self._transport.request("GET", path)
        return RZoneRecord.model_validate(data)

    def create(self, record: CreateRZoneRecord) -> RZoneRecord:
        path: str = self._path.replace(':zone_id', record.zone_id.hex)
        data = self._transport.request("POST", path, json=record.model_dump())
        return RZoneRecord.model_validate(data)

    def update(self, record: UpdateRZoneRecord) -> RZoneRecord:
        path: str = f"{self._path.replace(':zone_id', record.zone_id.hex)}/{record.id}"
        data = self._transport.request("POST", path, json=record.model_dump())
        return RZoneRecord.model_validate(data)

    def delete(self, zone_id: str | UUID, record_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        self._transport.request("DELETE", path)


class AsyncRZoneRecordsAPI(AsyncBaseAPI):

    async def list(self, zone_id: str | UUID) -> list[RZoneRecord]:
        data = await self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [RZoneRecord.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID, record_id: str | UUID) -> RZoneRecord:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        data = await self._transport.request("GET", path)
        return RZoneRecord.model_validate(data)

    async def create(self, record: CreateRZoneRecord) -> RZoneRecord:
        path: str = self._path.replace(':zone_id', record.zone_id.hex)
        data = await self._transport.request("POST", path, json=record.model_dump())
        return RZoneRecord.model_validate(data)

    async def update(self, record: UpdateRZoneRecord) -> RZoneRecord:
        path: str = f"{self._path.replace(':zone_id', record.zone_id.hex)}/{record.id}"
        data = await self._transport.request("POST", path, json=record.model_dump())
        return RZoneRecord.model_validate(data)

    async def delete(self, zone_id: str | UUID, record_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        await self._transport.request("DELETE", path)
