from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import ZoneServerStateEnum
from dnsmin.models.sync import ZoneSyncPolicy


class AZoneServer(BaseModel):
    """Provides an API response model for representing authoritative zone records."""

    zone_id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the zone associated with the relationship.',
        examples=[uuid4()],
    )
    """The unique identifier of the zone associated with the relationship."""

    server_id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the zone associated with the relationship.',
        examples=[uuid4()],
    )
    """The unique identifier of the zone associated with the relationship."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the authoritative zone record if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the authoritative zone record if any."""

    state: ZoneServerStateEnum = Field(
        title='Synchronization State',
        description='The synchronization state of the relationship.',
        examples=[uuid4()],
    )
    """The synchronization state of the relationship."""

    sync_policy: Optional[ZoneSyncPolicy] = Field(
        title='Synchronization Policy',
        description='The synchronization policy of the relationship.',
        default=None,
        examples=[ZoneSyncPolicy()],
    )
    """The synchronization policy of the relationship."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the authoritative zone record was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the authoritative zone record was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the authoritative zone record was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the authoritative zone record was last updated."""

    synchronized_at: Optional[datetime] = Field(
        title='Synchronized At',
        description='The timestamp representing when the zone was last synchronized.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the zone was last synchronized."""


class CreateAZoneServer(BaseModel):
    """Provides an API input model for creating authoritative zone records."""

    zone_id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the zone associated with the relationship.',
        examples=[uuid4()],
    )
    """The unique identifier of the zone associated with the relationship."""

    server_id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the zone associated with the relationship.',
        examples=[uuid4()],
    )
    """The unique identifier of the zone associated with the relationship."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the authoritative zone record if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the authoritative zone record if any."""

    state: ZoneServerStateEnum = Field(
        title='Synchronization State',
        description='The synchronization state of the relationship.',
        examples=[uuid4()],
    )
    """The synchronization state of the relationship."""

    sync_policy: Optional[ZoneSyncPolicy] = Field(
        title='Synchronization Policy',
        description='The synchronization policy of the relationship.',
        default=None,
        examples=[ZoneSyncPolicy()],
    )
    """The synchronization policy of the relationship."""


class UpdateAZoneServer(CreateAZoneServer):
    """Provides an API input model for updating authoritative zone records."""
