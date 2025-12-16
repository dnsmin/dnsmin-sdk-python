from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class View(BaseModel):
    """Provides an API response model for representing server views."""

    id: UUID = Field(
        title='View ID',
        description='The unique identifier of the server.',
        examples=[uuid4()],
    )
    """The unique identifier of the server."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the view.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the view."""

    name: str = Field(
        title='View Name',
        description='The name of the view.',
        examples=['trusted', 'internal', 'global'],
    )
    """The name of the view."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the view was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the view was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the view was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the view was last updated."""


class CreateView(BaseModel):
    """Provides an API input model for creating server views."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the view.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the view."""

    name: str = Field(
        title='View Name',
        description='The name of the view.',
        examples=['trusted', 'internal', 'global'],
    )
    """The name of the view."""


class UpdateView(CreateView):
    """Provides an API input model for updating server views."""

    id: UUID = Field(
        title='View ID',
        description='The unique identifier of the server.',
        examples=[uuid4()],
    )
    """The unique identifier of the server."""
