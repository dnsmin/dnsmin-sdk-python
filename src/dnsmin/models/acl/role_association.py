from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class RoleAssociation(BaseModel):
    """Provides an API response model for representing ACL role associations."""

    child_role_id: UUID = Field(
        title='Child Role ID',
        description='The unique identifier of the child role.',
        examples=[uuid4()],
    )
    """The unique identifier of the child role."""

    parent_role_id: UUID = Field(
        title='Parent Role ID',
        description='The unique identifier of the parent role.',
        examples=[uuid4()],
    )
    """The unique identifier of the parent role."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the association was created.',
        default_factory=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the association was created."""


class CreateRoleAssociation(BaseModel):
    """Provides an API input model for creating ACL role associations."""

    child_role_id: UUID = Field(
        title='Child Role ID',
        description='The unique identifier of the child role.',
        examples=[uuid4()],
    )
    """The unique identifier of the child role."""

    parent_role_id: UUID = Field(
        title='Parent Role ID',
        description='The unique identifier of the parent role.',
        examples=[uuid4()],
    )
    """The unique identifier of the parent role."""
