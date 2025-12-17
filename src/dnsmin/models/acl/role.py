from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Role(BaseModel):
    """Provides an API response model for representing ACL roles."""

    id: UUID = Field(
        title='Role ID',
        description='The unique identifier of the role.',
        examples=[uuid4()],
    )
    """The unique identifier of the role."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the role if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the role if any."""

    slug: str = Field(
        title='Role Slug',
        description='The slug of the role.',
        examples=['system_admin', 'tenant_admin', 'tenant_owner', 'zone_admin'],
    )
    """The slug of the role."""

    name: str = Field(
        title='Role Name',
        description='The name of the role.',
        examples=['System Admin', 'Tenant Admin', 'Tenant Owner', 'Zone Admin'],
    )
    """The name of the role."""

    description: str = Field(
        title='Role Description',
        description='The description of the role.',
        examples=[
            'Provides permissions for system administrators.',
            'Provides permissions for tenant administrators.',
            'Provides permissions for tenant owners.',
            'Provides permissions for zone managers.',
        ],
    )
    """The description of the role."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the role was created.',
        default_factory=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the role was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the role was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the role was last updated."""


class CreateRole(BaseModel):
    """Provides an API input model for creating ACL roles."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the role if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the role if any."""

    slug: str = Field(
        title='Role Slug',
        description='The slug of the role.',
        examples=['system_admin', 'tenant_admin', 'tenant_owner', 'zone_admin'],
    )
    """The slug of the role."""

    name: str = Field(
        title='Role Name',
        description='The name of the role.',
        examples=['System Admin', 'Tenant Admin', 'Tenant Owner', 'Zone Admin'],
    )
    """The name of the role."""

    description: str = Field(
        title='Role Description',
        description='The description of the role.',
        examples=[
            'Provides permissions for system administrators.',
            'Provides permissions for tenant administrators.',
            'Provides permissions for tenant owners.',
            'Provides permissions for zone managers.',
        ],
    )
    """The description of the role."""


class UpdateRole(CreateRole):
    """Provides an API input model for updating ACL roles."""

    id: UUID = Field(
        title='Role ID',
        description='The unique identifier of the role.',
        examples=[uuid4()],
    )
    """The unique identifier of the role."""
