from uuid import UUID

from dnsmin.models.zones.azone_record import AZoneRecord, CreateAZoneRecord, UpdateAZoneRecord
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class AZoneRecordsAPI(BaseAPI):

    def list(self, zone_id: str | UUID) -> list[AZoneRecord]:
        data = self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneRecord.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID, record_id: str | UUID) -> AZoneRecord:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        data = self._transport.request("GET", path)
        return AZoneRecord.model_validate(data)

    def create(self, record: CreateAZoneRecord) -> AZoneRecord:
        path: str = self._path.replace(':zone_id', record.zone_id.hex)
        data = self._transport.request("POST", path, json=record.model_dump())
        return AZoneRecord.model_validate(data)

    def update(self, record: UpdateAZoneRecord) -> AZoneRecord:
        path: str = f"{self._path.replace(':zone_id', record.zone_id.hex)}/{record.id}"
        data = self._transport.request("POST", path, json=record.model_dump())
        return AZoneRecord.model_validate(data)

    def delete(self, zone_id: str | UUID, record_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        self._transport.request("DELETE", path)


class AsyncAZoneRecordsAPI(AsyncBaseAPI):

    async def list(self, zone_id: str | UUID) -> list[AZoneRecord]:
        data = await self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneRecord.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID, record_id: str | UUID) -> AZoneRecord:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        data = await self._transport.request("GET", path)
        return AZoneRecord.model_validate(data)

    async def create(self, record: CreateAZoneRecord) -> AZoneRecord:
        path: str = self._path.replace(':zone_id', record.zone_id.hex)
        data = await self._transport.request("POST", path, json=record.model_dump())
        return AZoneRecord.model_validate(data)

    async def update(self, record: UpdateAZoneRecord) -> AZoneRecord:
        path: str = f"{self._path.replace(':zone_id', record.zone_id.hex)}/{record.id}"
        data = await self._transport.request("POST", path, json=record.model_dump())
        return AZoneRecord.model_validate(data)

    async def delete(self, zone_id: str | UUID, record_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{record_id}"
        await self._transport.request("DELETE", path)
