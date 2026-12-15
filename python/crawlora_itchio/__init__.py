"""Typed itch.io client for the Crawlora hosted API."""

from .platform import ItchioClient, AsyncItchioClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ItchioClient
AsyncClient = AsyncItchioClient
__version__ = '0.1.0'
DISPLAY_NAME = 'itch.io'
PLATFORM = 'itchio'
CONTRACT_REVISION = 'sha256:bdfae9fd23213d151e80d06cef25bd91e6f9b40c4cc33dd102b1e52631ca5fbf'

__all__ = [
    "ItchioClient", "AsyncItchioClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
