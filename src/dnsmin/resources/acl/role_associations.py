from uuid import UUID

from dnsmin.models.acl.role_association import RoleAssociation, CreateRoleAssociation
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class RoleAssociationsAPI(BaseAPI):

    def list(self) -> list[RoleAssociation]:
        data = self._transport.request("GET", self._path)
        return [RoleAssociation.model_validate(item) for item in data]

    def create(self, role_association: CreateRoleAssociation) -> RoleAssociation:
        data = self._transport.request("POST", self._path, json=role_association.model_dump())
        return RoleAssociation.model_validate(data)

    def delete(self, child_role_id: str | UUID, parent_role_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{child_role_id}/{parent_role_id}")


class AsyncRoleAssociationsAPI(AsyncBaseAPI):

    async def list(self) -> list[RoleAssociation]:
        data = await self._transport.request("POST", self._path)
        return [RoleAssociation.model_validate(item) for item in data]

    async def create(self, role_association: CreateRoleAssociation) -> RoleAssociation:
        data = await self._transport.request("POST", self._path, json=role_association.model_dump())
        return RoleAssociation.model_validate(data)

    async def delete(self, child_role_id: str | UUID, parent_role_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{child_role_id}/{parent_role_id}")
