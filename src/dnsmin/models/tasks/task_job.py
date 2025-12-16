from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import TaskJobStatusEnum


class TaskJob(BaseModel):
    """Provides an API response model for representing task jobs."""

    id: UUID = Field(
        title='Task Job ID',
        description='The unique identifier of the task job.',
        examples=[uuid4()],
    )
    """The unique identifier of the task job."""

    root_id: UUID = Field(
        title='Root ID',
        description='The unique identifier of the Celery root task associated with this task.',
        examples=[uuid4()],
    )
    """The unique identifier of the Celery root task associated with this task."""

    parent_id: Optional[UUID] = Field(
        title='Parent ID',
        description='The unique identifier of the Celery parent task associated with this task.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the Celery parent task associated with this task."""

    task_id: UUID = Field(
        title='Task ID',
        description='The unique identifier of the Celery task associated with this task.',
        examples=[uuid4()],
    )
    """The unique identifier of the Celery task associated with this task."""

    name: str = Field(
        title='Task Name',
        description='The name of the Celery task.',
    )
    """The name of the Celery task."""

    args: Optional[list] = Field(
        title='Task Arguments',
        description='The arguments of the Celery task.',
        default=None,
    )
    """The arguments of the Celery task."""

    kwargs: Optional[dict] = Field(
        title='Task Keyword Arguments',
        description='The keyword arguments of the Celery task.',
        default=None,
    )
    """The keyword arguments of the Celery task."""

    options: Optional[dict] = Field(
        title='Task Options',
        description='The options of the Celery task.',
        default=None,
    )
    """The options of the Celery task."""

    retries: int = Field(
        title='Task Retries',
        description='The total number of execution retries performed.',
    )
    """The total number of execution retries performed."""

    runtime: Optional[float] = Field(
        title='Task Runtime',
        description='The total runtime of the task job in seconds.',
        default=None,
    )
    """The total runtime of the task job in seconds."""

    output: Optional[str] = Field(
        title='Task Output',
        description='The captured STDOUT and STDERR of the task job.',
        default=None,
    )
    """The captured STDOUT and STDERR of the task job."""

    errors: Optional[str] = Field(
        title='Task Errors',
        description='The captured exception stacktraces of the task job.',
        default=None,
    )
    """The captured exception stacktraces of the task job."""

    status: TaskJobStatusEnum = Field(
        title='Task Status',
        description='The current status of the task job.',
        examples=[TaskJobStatusEnum.received, TaskJobStatusEnum.running, TaskJobStatusEnum.success],
    )
    """The current status of the task job."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the task job was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the task job was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the task job was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the task job was last updated."""

    started_at: Optional[datetime] = Field(
        title='Started At',
        description='The timestamp representing when the task job was started.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the task job was started."""

    ended_at: Optional[datetime] = Field(
        title='Ended At',
        description='The timestamp representing when the task job was completed.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the task job was completed."""
