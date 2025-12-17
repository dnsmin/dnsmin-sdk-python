from uuid import UUID

from dnsmin.models.acl.principal_role import PrincipalRole, CreatePrincipalRole
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class PrincipalRolesAPI(BaseAPI):

    def list(self) -> list[PrincipalRole]:
        data = self._transport.request("GET", self._path)
        return [PrincipalRole.model_validate(item) for item in data]

    def create(self, principal_role: CreatePrincipalRole) -> PrincipalRole:
        data = self._transport.request("POST", self._path, json=principal_role.model_dump())
        return PrincipalRole.model_validate(data)

    def delete(self, principal_id: str | UUID, role_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{principal_id}/{role_id}")


class AsyncPrincipalRolesAPI(AsyncBaseAPI):

    async def list(self) -> list[PrincipalRole]:
        data = await self._transport.request("POST", self._path)
        return [PrincipalRole.model_validate(item) for item in data]

    async def create(self, principal_role: CreatePrincipalRole) -> PrincipalRole:
        data = await self._transport.request("POST", self._path, json=principal_role.model_dump())
        return PrincipalRole.model_validate(data)

    async def delete(self, principal_id: str | UUID, role_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{principal_id}/{role_id}")
