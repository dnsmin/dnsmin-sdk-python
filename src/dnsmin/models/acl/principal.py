from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import PrincipalTypeEnum


class Principal(BaseModel):
    """Provides an API response model for representing ACL principals."""

    id: UUID = Field(
        title='Principal ID',
        description='The unique identifier of the principal.',
        examples=[uuid4()],
    )
    """The unique identifier of the principal."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the principal if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the principal if any."""

    type: PrincipalTypeEnum = Field(
        title='Principal Type',
        description='The type of the associated principal.',
        examples=[
            PrincipalTypeEnum.user,
            PrincipalTypeEnum.client,
        ],
    )
    """The type of the associated principal."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the principal was created.',
        default_factory=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the principal was created."""


class CreatePrincipal(BaseModel):
    """Provides an API input model for creating ACL principals."""

    id: UUID = Field(
        title='Principal ID',
        description='The unique identifier of the principal.',
        examples=[uuid4()],
    )
    """The unique identifier of the principal."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the principal if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the principal if any."""

    type: PrincipalTypeEnum = Field(
        title='Principal Type',
        description='The type of the associated principal.',
        examples=[
            PrincipalTypeEnum.user,
            PrincipalTypeEnum.client,
        ],
    )
    """The type of the associated principal."""
