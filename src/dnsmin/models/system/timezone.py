from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class Timezone(BaseModel):
    """Provides an API response model for representing timezones."""

    id: int = Field(
        title='Timezone ID',
        description='The unique identifier of the timezone.',
        examples=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    )
    """The unique identifier of the timezone."""

    name: str = Field(
        title='Timezone IANA Name',
        description='The unique IANA name for the timezone.',
        examples=['Africa/Johannesburg', 'America/Indiana/Indianapolis', 'Asia/Tokyo'],
    )
    """The unique IANA name for the timezone."""

    offset: int = Field(
        title='Timezone Offset',
        description='The offset from UTC in seconds for the timezone.',
    )
    """The offset from UTC in seconds for the timezone."""

    offset_dst: int = Field(
        title='Timezone DST Offset',
        description='The offset from UTC in seconds during daylight savings time for the timezone.',
    )
    """The offset from UTC in seconds during daylight savings time for the timezone."""

    created_at: datetime = Field(
        title='Created At',
        description='The timestamp representing when the timezone was created.',
        default=datetime.now,
        examples=[datetime.now()],
    )
    """The timestamp representing when the timezone was created."""

    updated_at: Optional[datetime] = Field(
        title='Updated At',
        description='The timestamp representing when the timezone was last updated.',
        default=None,
        examples=[datetime.now()],
    )
    """The timestamp representing when the timezone was last updated."""


class CreateTimezone(BaseModel):
    """Provides an API input model for creating timezones."""

    name: str = Field(
        title='Timezone IANA Name',
        description='The unique IANA name for the timezone.',
        examples=['Africa/Johannesburg', 'America/Indiana/Indianapolis', 'Asia/Tokyo'],
    )
    """The unique IANA name for the timezone."""

    offset: int = Field(
        title='Timezone Offset',
        description='The offset from UTC in seconds for the timezone.',
    )
    """The offset from UTC in seconds for the timezone."""

    offset_dst: int = Field(
        title='Timezone DST Offset',
        description='The offset from UTC in seconds during daylight savings time for the timezone.',
    )
    """The offset from UTC in seconds during daylight savings time for the timezone."""


class UpdateTimezone(CreateTimezone):
    """Provides an API input model for updating timezones."""

    id: int = Field(
        title='Timezone ID',
        description='The unique identifier of the timezone.',
        examples=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    )
    """The unique identifier of the timezone."""
