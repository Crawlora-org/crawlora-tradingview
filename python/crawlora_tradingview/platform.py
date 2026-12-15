"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class TradingViewClient(CrawloraClient):
    """Synchronous TradingView API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-tradingview-python/0.1.0')
        super().__init__(*args, **kwargs)

    def brokers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-brokers', params, response_type=response_type, timeout=timeout, headers=headers)

    def broker(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-broker', params, response_type=response_type, timeout=timeout, headers=headers)

    def dividend_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-dividend-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def earnings_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-earnings-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def economic_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-economic-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def economic_calendar_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-economic-calendar-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def economic_indicators(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-economic-indicators', params, response_type=response_type, timeout=timeout, headers=headers)

    def exchanges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-exchanges', params, response_type=response_type, timeout=timeout, headers=headers)

    def history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def ideas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-ideas', params, response_type=response_type, timeout=timeout, headers=headers)

    def idea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-idea', params, response_type=response_type, timeout=timeout, headers=headers)

    def idea_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-idea-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    def ipo_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-ipo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-market-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-market-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    def minds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-minds', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def news_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-news-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def news_story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-news-story', params, response_type=response_type, timeout=timeout, headers=headers)

    def option_chain(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-option-chain', params, response_type=response_type, timeout=timeout, headers=headers)

    def option_expirations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-option-expirations', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-screener', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener_fields(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-screener-fields', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener_indices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-screener-indices', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-screener-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    def scripts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-scripts', params, response_type=response_type, timeout=timeout, headers=headers)

    def script(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-script', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol_documents(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol-documents', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol_forecast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol-forecast', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol-related', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbol_technicals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-symbol-technicals', params, response_type=response_type, timeout=timeout, headers=headers)

    def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-user', params, response_type=response_type, timeout=timeout, headers=headers)

    def yield_curve(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-yield-curve', params, response_type=response_type, timeout=timeout, headers=headers)

    def yield_curve_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tradingview-yield-curve-countries', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncTradingViewClient(AsyncCrawloraClient):
    """Asynchronous TradingView API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-tradingview-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def brokers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-brokers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broker(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-broker', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dividend_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-dividend-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def earnings_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-earnings-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def economic_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-economic-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def economic_calendar_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-economic-calendar-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def economic_indicators(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-economic-indicators', params, response_type=response_type, timeout=timeout, headers=headers)

    async def exchanges(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-exchanges', params, response_type=response_type, timeout=timeout, headers=headers)

    async def history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ideas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-ideas', params, response_type=response_type, timeout=timeout, headers=headers)

    async def idea(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-idea', params, response_type=response_type, timeout=timeout, headers=headers)

    async def idea_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-idea-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ipo_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-ipo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-market-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_lists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-market-lists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def minds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-minds', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-news-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news_story(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-news-story', params, response_type=response_type, timeout=timeout, headers=headers)

    async def option_chain(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-option-chain', params, response_type=response_type, timeout=timeout, headers=headers)

    async def option_expirations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-option-expirations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-screener', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener_fields(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-screener-fields', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener_indices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-screener-indices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-screener-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scripts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-scripts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def script(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-script', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol_documents(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol-documents', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol_forecast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol-forecast', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol-related', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbol_technicals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-symbol-technicals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-user', params, response_type=response_type, timeout=timeout, headers=headers)

    async def yield_curve(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-yield-curve', params, response_type=response_type, timeout=timeout, headers=headers)

    async def yield_curve_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tradingview-yield-curve-countries', params, response_type=response_type, timeout=timeout, headers=headers)
