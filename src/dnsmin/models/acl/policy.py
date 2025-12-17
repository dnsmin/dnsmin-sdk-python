from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import ResourceTypeEnum, PrincipalTypeEnum


class Policy(BaseModel):
    """Provides an API response model for representing ACL policies."""

    id: UUID = Field(
        title='Policy ID',
        description='The unique identifier of the policy.',
        examples=[uuid4()],
    )
    """The unique identifier of the policy."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the policy if any."""

    resource_type: ResourceTypeEnum = Field(
        title='Resource Type',
        description='The resource type associated with the policy.',
        examples=[
            ResourceTypeEnum.auth_user,
            ResourceTypeEnum.auth_client,
            ResourceTypeEnum.auth_session,
            ResourceTypeEnum.zones_azone,
            ResourceTypeEnum.zones_rzone,
        ],
    )
    """The resource type associated with the policy."""

    resource_id: Optional[UUID] = Field(
        title='Resource ID',
        description='The unique identifier of the resource associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the resource associated with the policy if any."""

    principal_type: PrincipalTypeEnum = Field(
        title='Principal Type',
        description='The principal type associated with the policy.',
        examples=[
            PrincipalTypeEnum.role,
            PrincipalTypeEnum.tenant,
            PrincipalTypeEnum.client,
            PrincipalTypeEnum.user,
        ],
    )
    """The principal type associated with the policy."""

    principal_id: Optional[UUID] = Field(
        title='Principal ID',
        description='The unique identifier of the principal associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the principal associated with the policy if any."""

    permission: str = Field(
        title='Permission',
        description='The permission associated with the policy.',
    )
    """The permission associated with the policy."""

    deny: bool = Field(
        title='Deny Policy',
        description='Determines if the policy is an allow or deny policy.',
        default=False,
    )
    """Determines if the policy is an allow or deny policy."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the policy was created.',
        default_factory=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the policy was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the policy was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the policy was last updated."""


class CreatePolicy(BaseModel):
    """Provides an API input model for creating ACL policies."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the policy if any."""

    resource_type: ResourceTypeEnum = Field(
        title='Resource Type',
        description='The resource type associated with the policy.',
        examples=[
            ResourceTypeEnum.auth_user,
            ResourceTypeEnum.auth_client,
            ResourceTypeEnum.auth_session,
            ResourceTypeEnum.zones_azone,
            ResourceTypeEnum.zones_rzone,
        ],
    )
    """The resource type associated with the policy."""

    resource_id: Optional[UUID] = Field(
        title='Resource ID',
        description='The unique identifier of the resource associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the resource associated with the policy if any."""

    principal_type: PrincipalTypeEnum = Field(
        title='Principal Type',
        description='The principal type associated with the policy.',
        examples=[
            PrincipalTypeEnum.role,
            PrincipalTypeEnum.tenant,
            PrincipalTypeEnum.client,
            PrincipalTypeEnum.user,
        ],
    )
    """The principal type associated with the policy."""

    principal_id: Optional[UUID] = Field(
        title='Principal ID',
        description='The unique identifier of the principal associated with the policy if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the principal associated with the policy if any."""

    permission: str = Field(
        title='Permission',
        description='The permission associated with the policy.',
    )
    """The permission associated with the policy."""

    deny: bool = Field(
        title='Deny Policy',
        description='Determines if the policy is an allow or deny policy.',
        default=False,
    )
    """Determines if the policy is an allow or deny policy."""


class UpdatePolicy(CreatePolicy):
    """Provides an API input model for updating ACL policies."""

    id: UUID = Field(
        title='Policy ID',
        description='The unique identifier of the policy.',
        examples=[uuid4()],
    )
    """The unique identifier of the policy."""
