from uuid import UUID

from dnsmin.models.tenants.tenant import Tenant, CreateTenant, UpdateTenant
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class TenantsAPI(BaseAPI):

    def list(self) -> list[Tenant]:
        data = self._transport.request("GET", self._path)
        return [Tenant.model_validate(item) for item in data]

    def get(self, tenant_id: str | UUID) -> Tenant:
        data = self._transport.request("GET", f"{self._path}/{tenant_id}")
        return Tenant.model_validate(data)

    def create(self, tenant: CreateTenant) -> Tenant:
        data = self._transport.request("POST", self._path, json=tenant.model_dump())
        return Tenant.model_validate(data)

    def update(self, tenant: UpdateTenant) -> Tenant:
        data = self._transport.request("POST", f"{self._path}/{tenant.id}", json=tenant.model_dump())
        return Tenant.model_validate(data)

    def delete(self, tenant_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{tenant_id}")


class AsyncTenantsAPI(AsyncBaseAPI):

    async def list(self) -> list[Tenant]:
        data = await self._transport.request("POST", self._path)
        return [Tenant.model_validate(item) for item in data]

    async def get(self, tenant_id: str | UUID) -> Tenant:
        data = await self._transport.request("GET", f"{self._path}/{tenant_id}")
        return Tenant.model_validate(data)

    async def create(self, tenant: CreateTenant) -> Tenant:
        data = await self._transport.request("POST", self._path, json=tenant.model_dump())
        return Tenant.model_validate(data)

    async def update(self, tenant: UpdateTenant) -> Tenant:
        data = await self._transport.request("POST", f"{self._path}/{tenant.id}", json=tenant.model_dump())
        return Tenant.model_validate(data)

    async def delete(self, tenant_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{tenant_id}")
