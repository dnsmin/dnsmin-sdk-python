from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import RZoneKindEnum


class RZone(BaseModel):
    """Provides an API response model for representing recursive zones."""

    id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the recursive zone.',
        examples=[uuid4()],
    )
    """The unique identifier of the recursive zone."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the recursive zone if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the recursive zone if any."""

    fqdn: str = Field(
        title='Zone FQDN',
        description='The FQDN of the zone.',
        examples=['your-domain.com', 'third.level-domain.com', 'intranet-zone'],
    )
    """The FQDN of the zone."""

    kind: RZoneKindEnum = Field(
        title='Zone Kind',
        description='The kind of the zone.',
        examples=[
            RZoneKindEnum.NATIVE,
            RZoneKindEnum.FORWARDED,
        ],
    )
    """The kind of the zone."""

    servers: list[str] = Field(
        title='Zone Responders',
        description='The list of upstream servers to forward queries to.',
        examples=['1.1.1.1', '1.1.4.4', '1.1.8.8'],
    )
    """The list of upstream servers to forward queries to."""

    recursion_desired: Optional[bool] = Field(
        title='Recursion Desired',
        description='Whether or not the RD bit should be set in the upstream query for forwarded zone kinds.',
        default=None,
    )
    """Whether or not the RD bit should be set in the upstream query for forwarded zone kinds."""

    notify_allowed: Optional[bool] = Field(
        title='Allow Notifications',
        description='Whether or not to permit incoming NOTIFY to wipe cache for the forwarded zone kind.',
        default=None,
    )
    """Whether or not to permit incoming NOTIFY to wipe cache for the forwarded zone kind."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the recursive zone was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the recursive zone was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the recursive zone was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the recursive zone was last updated."""


class CreateRZone(BaseModel):
    """Provides an API input model for creating recursive zones."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the recursive zone if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the recursive zone if any."""

    fqdn: str = Field(
        title='Zone FQDN',
        description='The FQDN of the zone.',
        examples=['your-domain.com', 'third.level-domain.com', 'intranet-zone'],
    )
    """The FQDN of the zone."""

    kind: RZoneKindEnum = Field(
        title='Zone Kind',
        description='The kind of the zone.',
        examples=[
            RZoneKindEnum.NATIVE,
            RZoneKindEnum.FORWARDED,
        ],
    )
    """The kind of the zone."""

    servers: list[str] = Field(
        title='Zone Responders',
        description='The list of upstream servers to forward queries to.',
        examples=['1.1.1.1', '1.1.4.4', '1.1.8.8'],
    )
    """The list of upstream servers to forward queries to."""

    recursion_desired: Optional[bool] = Field(
        title='Recursion Desired',
        description='Whether or not the RD bit should be set in the upstream query for forwarded zone kinds.',
        default=None,
    )
    """Whether or not the RD bit should be set in the upstream query for forwarded zone kinds."""

    notify_allowed: Optional[bool] = Field(
        title='Allow Notifications',
        description='Whether or not to permit incoming NOTIFY to wipe cache for the forwarded zone kind.',
        default=None,
    )
    """Whether or not to permit incoming NOTIFY to wipe cache for the forwarded zone kind."""


class UpdateRZone(CreateRZone):
    """Provides an API input model for updating recursive zones."""

    id: UUID = Field(
        title='Zone ID',
        description='The unique identifier of the recursive zone.',
        examples=[uuid4()],
    )
    """The unique identifier of the recursive zone."""
