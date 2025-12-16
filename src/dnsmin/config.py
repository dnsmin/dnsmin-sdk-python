import ssl
from dataclasses import dataclass

from .enums import ApiVersionEnum


@dataclass
class Config:
    """Provides a configuration interface for DNSMin API clients."""
    base_url: str
    token_url: str
    client_id: str
    client_secret: str
    timeout: float = 10.0
    version: ApiVersionEnum = ApiVersionEnum.v1
