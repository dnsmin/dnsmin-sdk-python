from uuid import UUID

from dnsmin.models.zones.azone_server import AZoneServer, CreateAZoneServer, UpdateAZoneServer
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class AZoneServersAPI(BaseAPI):

    def list(self, zone_id: str | UUID) -> list[AZoneServer]:
        data = self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneServer.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID, server_id: str | UUID) -> AZoneServer:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{server_id}"
        data = self._transport.request("GET", path)
        return AZoneServer.model_validate(data)

    def create(self, relationship: CreateAZoneServer) -> AZoneServer:
        path: str = self._path.replace(':zone_id', relationship.zone_id.hex)
        data = self._transport.request("POST", path, json=relationship.model_dump())
        return AZoneServer.model_validate(data)

    def update(self, relationship: UpdateAZoneServer) -> AZoneServer:
        path: str = f"{self._path.replace(':zone_id', relationship.zone_id.hex)}/{relationship.id}"
        data = self._transport.request("POST", path, json=relationship.model_dump())
        return AZoneServer.model_validate(data)

    def delete(self, zone_id: str | UUID, server_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{server_id}"
        self._transport.request("DELETE", path)


class AsyncAZoneServersAPI(AsyncBaseAPI):

    async def list(self, zone_id: str | UUID) -> list[AZoneServer]:
        data = await self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneServer.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID, server_id: str | UUID) -> AZoneServer:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{server_id}"
        data = await self._transport.request("GET", path)
        return AZoneServer.model_validate(data)

    async def create(self, relationship: CreateAZoneServer) -> AZoneServer:
        path: str = self._path.replace(':zone_id', relationship.zone_id.hex)
        data = await self._transport.request("POST", path, json=relationship.model_dump())
        return AZoneServer.model_validate(data)

    async def update(self, relationship: UpdateAZoneServer) -> AZoneServer:
        path: str = f"{self._path.replace(':zone_id', relationship.zone_id.hex)}/{relationship.id}"
        data = await self._transport.request("POST", path, json=relationship.model_dump())
        return AZoneServer.model_validate(data)

    async def delete(self, zone_id: str | UUID, server_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{server_id}"
        await self._transport.request("DELETE", path)
