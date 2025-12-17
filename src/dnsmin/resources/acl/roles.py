from uuid import UUID

from dnsmin.models.acl.role import Role, CreateRole, UpdateRole
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class RolesAPI(BaseAPI):

    def list(self) -> list[Role]:
        data = self._transport.request("GET", self._path)
        return [Role.model_validate(item) for item in data]

    def get(self, role_id: str | UUID) -> Role:
        data = self._transport.request("GET", f"{self._path}/{role_id}")
        return Role.model_validate(data)

    def create(self, role: CreateRole) -> Role:
        data = self._transport.request("POST", self._path, json=role.model_dump())
        return Role.model_validate(data)

    def update(self, role: UpdateRole) -> Role:
        data = self._transport.request("POST", f"{self._path}/{role.id}", json=role.model_dump())
        return Role.model_validate(data)

    def delete(self, role_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{role_id}")


class AsyncRolesAPI(AsyncBaseAPI):

    async def list(self) -> list[Role]:
        data = await self._transport.request("POST", self._path)
        return [Role.model_validate(item) for item in data]

    async def get(self, role_id: str | UUID) -> Role:
        data = await self._transport.request("GET", f"{self._path}/{role_id}")
        return Role.model_validate(data)

    async def create(self, role: CreateRole) -> Role:
        data = await self._transport.request("POST", self._path, json=role.model_dump())
        return Role.model_validate(data)

    async def update(self, role: UpdateRole) -> Role:
        data = await self._transport.request("POST", f"{self._path}/{role.id}", json=role.model_dump())
        return Role.model_validate(data)

    async def delete(self, role_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{role_id}")
