from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Network(BaseModel):
    """Provides an API response model for representing server networks."""

    id: UUID = Field(
        title='Network ID',
        description='The unique identifier of the server.',
        examples=[uuid4()],
    )
    """The unique identifier of the server."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the network.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the network."""

    view_id: UUID = Field(
        title='View ID',
        description='The unique identifier of the view associated with the network.',
        examples=[uuid4()],
    )
    """The unique identifier of the view associated with the network."""

    network: str = Field(
        title='Network CIDR',
        description='The CIDR specification of the network.',
        examples=['1.1.1.1/8', '192.168.1.0/24', '10.0.1.2/16'],
    )
    """The CIDR specification of the network."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the network was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the network was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the network was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the network was last updated."""


class CreateNetwork(BaseModel):
    """Provides an API input model for creating server networks."""

    server_id: UUID = Field(
        title='Server ID',
        description='The unique identifier of the server associated with the network.',
        examples=[uuid4()],
    )
    """The unique identifier of the server associated with the network."""

    view_id: UUID = Field(
        title='View ID',
        description='The unique identifier of the view associated with the network.',
        examples=[uuid4()],
    )
    """The unique identifier of the view associated with the network."""

    network: str = Field(
        title='Network CIDR',
        description='The CIDR specification of the network.',
        examples=['1.1.1.1/8', '192.168.1.0/24', '10.0.1.2/16'],
    )
    """The CIDR specification of the network."""


class UpdateNetwork(CreateNetwork):
    """Provides an API input model for updating server networks."""

    id: UUID = Field(
        title='Network ID',
        description='The unique identifier of the server.',
        examples=[uuid4()],
    )
    """The unique identifier of the server."""
