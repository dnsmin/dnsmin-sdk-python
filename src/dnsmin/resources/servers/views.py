from uuid import UUID

from dnsmin.models.servers.view import View, CreateView, UpdateView
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class ViewsAPI(BaseAPI):

    def list(self, server_id: str | UUID) -> list[View]:
        data = self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [View.model_validate(item) for item in data]

    def get(self, server_id: str | UUID, view_id: str | UUID) -> View:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{view_id}"
        data = self._transport.request("GET", path)
        return View.model_validate(data)

    def create(self, view: CreateView) -> View:
        path: str = self._path.replace(':server_id', view.server_id.hex)
        data = self._transport.request("POST", path, json=view.model_dump())
        return View.model_validate(data)

    def update(self, view: UpdateView) -> View:
        path: str = f"{self._path.replace(':server_id', view.server_id.hex)}/{view.id}"
        data = self._transport.request("POST", path, json=view.model_dump())
        return View.model_validate(data)

    def delete(self, server_id: str | UUID, view_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{view_id}"
        self._transport.request("DELETE", path)


class AsyncViewsAPI(AsyncBaseAPI):

    async def list(self, server_id: str | UUID) -> list[View]:
        data = await self._transport.request("GET", self._path.replace(':server_id', str(server_id)))
        return [View.model_validate(item) for item in data]

    async def get(self, server_id: str | UUID, view_id: str | UUID) -> View:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{view_id}"
        data = await self._transport.request("GET", path)
        return View.model_validate(data)

    async def create(self, view: CreateView) -> View:
        path: str = self._path.replace(':server_id', view.server_id.hex)
        data = await self._transport.request("POST", path, json=view.model_dump())
        return View.model_validate(data)

    async def update(self, view: UpdateView) -> View:
        path: str = f"{self._path.replace(':server_id', view.server_id.hex)}/{view.id}"
        data = await self._transport.request("POST", path, json=view.model_dump())
        return View.model_validate(data)

    async def delete(self, server_id: str | UUID, view_id: str | UUID) -> None:
        path: str = f"{self._path.replace(':server_id', str(server_id))}/{view_id}"
        await self._transport.request("DELETE", path)
