from dnsmin.models.system.timezone import Timezone, CreateTimezone, UpdateTimezone
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class TimezonesAPI(BaseAPI):

    def list(self) -> list[Timezone]:
        data = self._transport.request("GET", self._path)
        return [Timezone.model_validate(item) for item in data]

    def get(self, timezone_id: int) -> Timezone:
        data = self._transport.request("GET", f"{self._path}/{timezone_id}")
        return Timezone.model_validate(data)

    def create(self, timezone: CreateTimezone) -> Timezone:
        data = self._transport.request("POST", self._path, json=timezone.model_dump())
        return Timezone.model_validate(data)

    def update(self, timezone: UpdateTimezone) -> Timezone:
        data = self._transport.request("POST", f"{self._path}/{timezone.id}", json=timezone.model_dump())
        return Timezone.model_validate(data)

    def delete(self, timezone_id: int) -> None:
        self._transport.request("DELETE", f"{self._path}/{timezone_id}")


class AsyncTimezonesAPI(AsyncBaseAPI):

    async def list(self) -> list[Timezone]:
        data = await self._transport.request("POST", self._path)
        return [Timezone.model_validate(item) for item in data]

    async def get(self, timezone_id: int) -> Timezone:
        data = await self._transport.request("GET", f"{self._path}/{timezone_id}")
        return Timezone.model_validate(data)

    async def create(self, timezone: CreateTimezone) -> Timezone:
        data = await self._transport.request("POST", self._path, json=timezone.model_dump())
        return Timezone.model_validate(data)

    async def update(self, timezone: UpdateTimezone) -> Timezone:
        data = await self._transport.request("POST", f"{self._path}/{timezone.id}", json=timezone.model_dump())
        return Timezone.model_validate(data)

    async def delete(self, timezone_id: int) -> None:
        await self._transport.request("DELETE", f"{self._path}/{timezone_id}")
