from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from dnsmin.enums import UserStatusEnum


class User(BaseModel):
    """Provides an API response model for representing users."""

    id: UUID = Field(
        title='User ID',
        description='The unique identifier of the user.',
        examples=[uuid4()],
    )
    """The unique identifier of the user."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the user (if any).',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the user (if any)."""

    username: str = Field(
        title='Username',
        description='The username of the user.',
        examples=['YourName', 'your.name@your-domain.com'],
    )
    """The username of the user."""

    email: Optional[str] = Field(
        title='Email',
        description='The email address of the user.',
        examples=['your.name@yourdomain.com'],
    )
    """The email address of the user."""

    phone_number: Optional[str] = Field(
        title='Phone Number',
        description='The phone number of the user in E.164 format.',
        examples=['17685551234', '18005554321'],
    )
    """The phone number of the user in E.164 format."""

    status: UserStatusEnum = Field(
        title='Status',
        description='The status of the user.',
        default=UserStatusEnum.pending,
        examples=[
            UserStatusEnum.pending.value,
            UserStatusEnum.invited.value,
            UserStatusEnum.active.value,
            UserStatusEnum.suspended.value,
            UserStatusEnum.disabled.value,
        ],
    )
    """The status of the user."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the user was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the user was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the user was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the user was last updated."""

    authenticated_at: Optional[datetime] = Field(
        title='Authenticated At',
        description='The timestamp representing when the user was last authenticated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the user was last authenticated."""


class CreateUser(BaseModel):
    """Provides an API input model for creating users."""

    tenant_id: Optional[UUID] = Field(
        title='Tenant ID',
        description='The unique identifier of the tenant associated with the user if any.',
        default=None,
        examples=[uuid4()],
    )
    """The unique identifier of the tenant associated with the user if any."""

    username: str = Field(
        title='Username',
        description='The username of the user.',
        examples=['YourName', 'your.name@your-domain.com'],
    )
    """The username of the user."""

    password: str = Field(
        title='Password',
        description='The password of the user.',
    )
    """The password of the user."""

    email: Optional[str] = Field(
        title='Email',
        description='The email address of the user.',
        examples=['your.name@yourdomain.com'],
    )
    """The email address of the user."""

    phone_number: Optional[str] = Field(
        title='Phone Number',
        description='The phone number of the user in E.164 format.',
        examples=['17685551234', '18005554321'],
    )
    """The phone number of the user in E.164 format."""

    status: UserStatusEnum = Field(
        title='Status',
        description='The status of the user.',
        default=UserStatusEnum.pending,
        examples=[
            UserStatusEnum.pending.value,
            UserStatusEnum.invited.value,
            UserStatusEnum.active.value,
            UserStatusEnum.suspended.value,
            UserStatusEnum.disabled.value,
        ],
    )
    """The status of the user."""


class UpdateUser(CreateUser):
    """Provides an API input model for updating users."""

    id: UUID = Field(
        title='User ID',
        description='The unique identifier of the user.',
        examples=[uuid4()],
    )
    """The unique identifier of the user."""

    password: Optional[str] = Field(
        title='Password',
        description='The password of the user.',
        default=None,
    )
    """The password of the user."""
