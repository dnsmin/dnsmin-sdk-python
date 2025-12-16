from dnsmin.transport import Transport, AsyncTransport
from dnsmin.resources import BaseAPI, AsyncBaseAPI
from dnsmin.resources.tasks.task_jobs import TaskJobsAPI, AsyncTaskJobsAPI


class TasksAPI(BaseAPI):
    """Provides a synchronous API client for managing task resources."""

    jobs: TaskJobsAPI
    """Provides a synchronous API client for managing task job resources."""
    
    def __init__(self, path: str, transport: Transport):
        super().__init__(path, transport)
        self.stopgap_domains = TaskJobsAPI(f"{self._path}/jobs", transport)


class AsyncTasksAPI(AsyncBaseAPI):
    """Provides an asynchronous API client for managing task resources."""

    jobs: AsyncTaskJobsAPI
    """Provides an asynchronous API client for managing task job resources."""

    def __init__(self, path: str, transport: AsyncTransport):
        super().__init__(path, transport)
        self.stopgap_domains = AsyncTaskJobsAPI(f"{self._path}/jobs", transport)
