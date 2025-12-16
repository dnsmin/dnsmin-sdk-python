from uuid import UUID

from dnsmin.models.zones.azone_metadata import AZoneMetadata, CreateAZoneMetadata, UpdateAZoneMetadata
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class AZoneMetadataAPI(BaseAPI):

    def list(self, zone_id: str | UUID) -> list[AZoneMetadata]:
        data = self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneMetadata.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID, metadata_id: str | UUID) -> AZoneMetadata:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{metadata_id}"
        data = self._transport.request("GET", path)
        return AZoneMetadata.model_validate(data)

    def create(self, metadata: CreateAZoneMetadata) -> AZoneMetadata:
        path: str = self._path.replace(':zone_id', metadata.zone_id.hex)
        data = self._transport.request("POST", path, json=metadata.model_dump())
        return AZoneMetadata.model_validate(data)

    def update(self, metadata: UpdateAZoneMetadata) -> AZoneMetadata:
        path: str = f"{self._path.replace(':zone_id', metadata.zone_id.hex)}/{metadata.id}"
        data = self._transport.request("POST", path, json=metadata.model_dump())
        return AZoneMetadata.model_validate(data)

    def delete(self, zone_id: str | UUID, metadata_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{metadata_id}"
        self._transport.request("DELETE", path)


class AsyncAZoneMetadataAPI(AsyncBaseAPI):

    async def list(self, zone_id: str | UUID) -> list[AZoneMetadata]:
        data = await self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneMetadata.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID, metadata_id: str | UUID) -> AZoneMetadata:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{metadata_id}"
        data = await self._transport.request("GET", path)
        return AZoneMetadata.model_validate(data)

    async def create(self, metadata: CreateAZoneMetadata) -> AZoneMetadata:
        path: str = self._path.replace(':zone_id', metadata.zone_id.hex)
        data = await self._transport.request("POST", path, json=metadata.model_dump())
        return AZoneMetadata.model_validate(data)

    async def update(self, metadata: UpdateAZoneMetadata) -> AZoneMetadata:
        path: str = f"{self._path.replace(':zone_id', metadata.zone_id.hex)}/{metadata.id}"
        data = await self._transport.request("POST", path, json=metadata.model_dump())
        return AZoneMetadata.model_validate(data)

    async def delete(self, zone_id: str | UUID, metadata_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{metadata_id}"
        await self._transport.request("DELETE", path)
