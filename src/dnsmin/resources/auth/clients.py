from uuid import UUID

from dnsmin.models.auth.client import Client, CreateClient, UpdateClient
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class ClientsAPI(BaseAPI):

    def list(self) -> list[Client]:
        data = self._transport.request("GET", self._path)
        return [Client.model_validate(item) for item in data]

    def get(self, client_id: str | UUID) -> Client:
        data = self._transport.request("GET", f"{self._path}/{client_id}")
        return Client.model_validate(data)

    def create(self, client: CreateClient) -> Client:
        data = self._transport.request("POST", self._path, json=client.model_dump())
        return Client.model_validate(data)

    def update(self, client: UpdateClient) -> Client:
        data = self._transport.request("POST", f"{self._path}/{client.id}", json=client.model_dump())
        return Client.model_validate(data)

    def delete(self, client_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{client_id}")


class AsyncClientsAPI(AsyncBaseAPI):

    async def list(self) -> list[Client]:
        data = await self._transport.request("POST", self._path)
        return [Client.model_validate(item) for item in data]

    async def get(self, client_id: str | UUID) -> Client:
        data = await self._transport.request("GET", f"{self._path}/{client_id}")
        return Client.model_validate(data)

    async def create(self, client: CreateClient) -> Client:
        data = await self._transport.request("POST", self._path, json=client.model_dump())
        return Client.model_validate(data)

    async def update(self, client: UpdateClient) -> Client:
        data = await self._transport.request("POST", f"{self._path}/{client.id}", json=client.model_dump())
        return Client.model_validate(data)

    async def delete(self, client_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{client_id}")
