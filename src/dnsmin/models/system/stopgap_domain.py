from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class StopgapDomain(BaseModel):
    """Provides an API response model for representing stopgap domains."""

    id: UUID = Field(
        title='Stopgap Domain ID',
        description='The unique identifier of the stopgap domain.',
        examples=[uuid4()],
    )
    """The unique identifier of the stopgap domain."""

    name: str = Field(
        title='Stopgap Domain Friendly Name',
        description='The friendly name of the stopgap domain.',
        examples=['US Tenants', 'European Tenants'],
    )
    """The friendly name of the stopgap domain."""

    fqdn: str = Field(
        title='Stopgap FQDN',
        description='The FQDN for the base stopgap domain.',
    )
    """The FQDN for the base stopgap domain."""

    restricted_hosts: Optional[list[str]] = Field(
        title='Restricted Hosts',
        description='The list of hostnames that are restricted from use by tenants.',
    )
    """The list of hostnames that are restricted from use by tenants."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the stopgap domain was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the stopgap domain was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the stopgap domain was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the stopgap domain was last updated."""


class CreateStopgapDomain(BaseModel):
    """Provides an API input model for creating stopgap domains."""

    name: str = Field(
        title='Stopgap Domain Friendly Name',
        description='The friendly name of the stopgap domain.',
        examples=['US Tenants', 'European Tenants'],
    )
    """The friendly name of the stopgap domain."""

    fqdn: str = Field(
        title='Stopgap FQDN',
        description='The FQDN for the base stopgap domain.',
    )
    """The FQDN for the base stopgap domain."""

    restricted_hosts: Optional[list[str]] = Field(
        title='Restricted Hosts',
        description='The list of hostnames that are restricted from use by tenants.',
    )
    """The list of hostnames that are restricted from use by tenants."""


class UpdateStopgapDomain(CreateStopgapDomain):
    """Provides an API input model for updating stopgap domains."""

    id: UUID = Field(
        title='Stopgap Domain ID',
        description='The unique identifier of the stopgap domain.',
        examples=[uuid4()],
    )
    """The unique identifier of the stopgap domain."""
