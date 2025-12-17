from uuid import UUID

from dnsmin.models.acl.policy import Policy, CreatePolicy, UpdatePolicy
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class PoliciesAPI(BaseAPI):

    def list(self) -> list[Policy]:
        data = self._transport.request("GET", self._path)
        return [Policy.model_validate(item) for item in data]

    def get(self, policy_id: str | UUID) -> Policy:
        data = self._transport.request("GET", f"{self._path}/{policy_id}")
        return Policy.model_validate(data)

    def create(self, policy: CreatePolicy) -> Policy:
        data = self._transport.request("POST", self._path, json=policy.model_dump())
        return Policy.model_validate(data)

    def update(self, policy: UpdatePolicy) -> Policy:
        data = self._transport.request("POST", f"{self._path}/{policy.id}", json=policy.model_dump())
        return Policy.model_validate(data)

    def delete(self, policy_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{policy_id}")


class AsyncPoliciesAPI(AsyncBaseAPI):

    async def list(self) -> list[Policy]:
        data = await self._transport.request("POST", self._path)
        return [Policy.model_validate(item) for item in data]

    async def get(self, policy_id: str | UUID) -> Policy:
        data = await self._transport.request("GET", f"{self._path}/{policy_id}")
        return Policy.model_validate(data)

    async def create(self, policy: CreatePolicy) -> Policy:
        data = await self._transport.request("POST", self._path, json=policy.model_dump())
        return Policy.model_validate(data)

    async def update(self, policy: UpdatePolicy) -> Policy:
        data = await self._transport.request("POST", f"{self._path}/{policy.id}", json=policy.model_dump())
        return Policy.model_validate(data)

    async def delete(self, policy_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{policy_id}")
