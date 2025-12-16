from uuid import UUID

from dnsmin.models.zones.azone_crypto_key import AZoneCryptoKey, CreateAZoneCryptoKey, UpdateAZoneCryptoKey
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class AZoneCryptoKeysAPI(BaseAPI):

    def list(self, zone_id: str | UUID) -> list[AZoneCryptoKey]:
        data = self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneCryptoKey.model_validate(item) for item in data]

    def get(self, zone_id: str | UUID, crypto_key_id: str | UUID) -> AZoneCryptoKey:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{crypto_key_id}"
        data = self._transport.request("GET", path)
        return AZoneCryptoKey.model_validate(data)

    def create(self, crypto_key: CreateAZoneCryptoKey) -> AZoneCryptoKey:
        path: str = self._path.replace(':zone_id', crypto_key.zone_id.hex)
        data = self._transport.request("POST", path, json=crypto_key.model_dump())
        return AZoneCryptoKey.model_validate(data)

    def update(self, crypto_key: UpdateAZoneCryptoKey) -> AZoneCryptoKey:
        path: str = f"{self._path.replace(':zone_id', crypto_key.zone_id.hex)}/{crypto_key.id}"
        data = self._transport.request("POST", path, json=crypto_key.model_dump())
        return AZoneCryptoKey.model_validate(data)

    def delete(self, zone_id: str | UUID, crypto_key_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{crypto_key_id}"
        self._transport.request("DELETE", path)


class AsyncAZoneCryptoKeysAPI(AsyncBaseAPI):

    async def list(self, zone_id: str | UUID) -> list[AZoneCryptoKey]:
        data = await self._transport.request("GET", self._path.replace(':zone_id', str(zone_id)))
        return [AZoneCryptoKey.model_validate(item) for item in data]

    async def get(self, zone_id: str | UUID, crypto_key_id: str | UUID) -> AZoneCryptoKey:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{crypto_key_id}"
        data = await self._transport.request("GET", path)
        return AZoneCryptoKey.model_validate(data)

    async def create(self, crypto_key: CreateAZoneCryptoKey) -> AZoneCryptoKey:
        path: str = self._path.replace(':zone_id', crypto_key.zone_id.hex)
        data = await self._transport.request("POST", path, json=crypto_key.model_dump())
        return AZoneCryptoKey.model_validate(data)

    async def update(self, crypto_key: UpdateAZoneCryptoKey) -> AZoneCryptoKey:
        path: str = f"{self._path.replace(':zone_id', crypto_key.zone_id.hex)}/{crypto_key.id}"
        data = await self._transport.request("POST", path, json=crypto_key.model_dump())
        return AZoneCryptoKey.model_validate(data)

    async def delete(self, zone_id: str | UUID, crypto_key_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':zone_id', str(zone_id))}/{crypto_key_id}"
        await self._transport.request("DELETE", path)
