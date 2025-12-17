from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class PrincipalRole(BaseModel):
    """Provides an API response model for representing ACL principal role associations."""

    principal_id: UUID = Field(
        title='Principal ID',
        description='The unique identifier of the principal.',
        examples=[uuid4()],
    )
    """The unique identifier of the principal."""

    role_id: UUID = Field(
        title='Role ID',
        description='The unique identifier of the role.',
        examples=[uuid4()],
    )
    """The unique identifier of the role."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the association was created.',
        default_factory=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the association was created."""


class CreatePrincipalRole(BaseModel):
    """Provides an API input model for creating ACL principal role associations."""

    principal_id: UUID = Field(
        title='Principal ID',
        description='The unique identifier of the principal.',
        examples=[uuid4()],
    )
    """The unique identifier of the principal."""

    role_id: UUID = Field(
        title='Role ID',
        description='The unique identifier of the role.',
        examples=[uuid4()],
    )
    """The unique identifier of the role."""
