"""Typed TradingView client for the Crawlora hosted API."""

from .platform import TradingViewClient, AsyncTradingViewClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TradingViewClient
AsyncClient = AsyncTradingViewClient
__version__ = '0.1.0'
DISPLAY_NAME = 'TradingView'
PLATFORM = 'tradingview'
CONTRACT_REVISION = 'sha256:0c19f4846b578bc4f9db26a300cb8d9207beac7882b27258540da1b05d42a3c3'

__all__ = [
    "TradingViewClient", "AsyncTradingViewClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
