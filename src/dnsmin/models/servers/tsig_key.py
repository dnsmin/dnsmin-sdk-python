from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class TSIGKey(BaseModel):
    """Provides an API response model for representing server TSIG keys."""

    id: UUID = Field(
        title='TSIG Key ID',
        description='The unique identifier of the TSIG key.',
        examples=[uuid4()],
    )
    """The unique identifier of the TSIG key."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the TSIG key.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the TSIG key."""

    internal_id: Optional[str] = Field(
        title='TSIG Key Internal ID',
        description='The internal identifier, read only.',
        default=None,
    )
    """The internal identifier, read only."""

    algorithm: str = Field(
        title='TSIG Key Algorithm',
        description='The algorithm of the TSIG key.',
    )
    """The algorithm of the TSIG key."""

    key: str = Field(
        title='TSIG Key Secret Key',
        description='The base64 encoded secret key.',
    )
    """The base64 encoded secret key."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the TSIG key was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the TSIG key was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the TSIG key was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the TSIG key was last updated."""


class CreateTSIGKey(BaseModel):
    """Provides an API input model for creating server TSIG keys."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the TSIG key.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the TSIG key."""

    algorithm: str = Field(
        title='TSIG Key Algorithm',
        description='The algorithm of the TSIG key.',
    )
    """The algorithm of the TSIG key."""

    key: str = Field(
        title='TSIG Key Secret Key',
        description='The base64 encoded secret key.',
    )
    """The base64 encoded secret key."""


class UpdateTSIGKey(CreateTSIGKey):
    """Provides an API input model for updating server TSIG keys."""

    id: UUID = Field(
        title='TSIG Key ID',
        description='The unique identifier of the TSIG key.',
        examples=[uuid4()],
    )
    """The unique identifier of the TSIG key."""
