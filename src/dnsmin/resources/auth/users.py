from uuid import UUID

from dnsmin.models.auth.user import User, CreateUser, UpdateUser
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class UsersAPI(BaseAPI):

    def list(self) -> list[User]:
        data = self._transport.request("GET", self._path)
        return [User.model_validate(item) for item in data]

    def get(self, user_id: str | UUID) -> User:
        data = self._transport.request("GET", f"{self._path}/{user_id}")
        return User.model_validate(data)

    def create(self, user: CreateUser) -> User:
        data = self._transport.request("POST", self._path, json=user.model_dump())
        return User.model_validate(data)

    def update(self, user: UpdateUser) -> User:
        data = self._transport.request("POST", f"{self._path}/{user.id}", json=user.model_dump())
        return User.model_validate(data)

    def delete(self, user_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{user_id}")


class AsyncUsersAPI(AsyncBaseAPI):

    async def list(self) -> list[User]:
        data = await self._transport.request("GET", self._path)
        return [User.model_validate(item) for item in data]

    async def get(self, user_id: str | UUID) -> User:
        data = await self._transport.request("GET", f"{self._path}/{user_id}")
        return User.model_validate(data)

    async def create(self, user: CreateUser) -> User:
        data = await self._transport.request("POST", self._path, json=user.model_dump())
        return User.model_validate(data)

    async def update(self, user: UpdateUser) -> User:
        data = await self._transport.request("POST", f"{self._path}/{user.id}", json=user.model_dump())
        return User.model_validate(data)

    async def delete(self, user_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{user_id}")
