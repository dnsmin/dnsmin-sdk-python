from uuid import UUID

from dnsmin.models.tasks.task_job import TaskJob
from dnsmin.resources import BaseAPI, AsyncBaseAPI


class TaskJobsAPI(BaseAPI):

    def list(self) -> list[TaskJob]:
        data = self._transport.request("GET", self._path)
        return [TaskJob.model_validate(item) for item in data]

    def get(self, task_job_id: str | UUID) -> TaskJob:
        data = self._transport.request("GET", f"{self._path}/{task_job_id}")
        return TaskJob.model_validate(data)

    def delete(self, task_job_id: str | UUID) -> None:
        self._transport.request("DELETE", f"{self._path}/{task_job_id}")


class AsyncTaskJobsAPI(AsyncBaseAPI):

    async def list(self) -> list[TaskJob]:
        data = await self._transport.request("POST", self._path)
        return [TaskJob.model_validate(item) for item in data]

    async def get(self, task_job_id: str | UUID) -> TaskJob:
        data = await self._transport.request("GET", f"{self._path}/{task_job_id}")
        return TaskJob.model_validate(data)

    async def delete(self, task_job_id: str | UUID) -> None:
        await self._transport.request("DELETE", f"{self._path}/{task_job_id}")
