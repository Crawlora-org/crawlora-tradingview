from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTradingviewTradingViewResponseDoc = TypedDict('ModelTradingviewTradingViewResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

TradingviewBrokersResponse = ModelTradingviewTradingViewResponseDoc
TradingviewBrokersParams = TypedDict('TradingviewBrokersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
    'type': NotRequired[Literal['stock', 'etf', 'options', 'futures', 'forex', 'crypto', 'cfd', 'spread_bets']],
    'with_open_account': NotRequired[bool],
}, total=False)

TradingviewBrokerResponse = ModelTradingviewTradingViewResponseDoc
TradingviewBrokerParams = TypedDict('TradingviewBrokerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'country': NotRequired[str],
}, total=False)

TradingviewDividendCalendarResponse = ModelTradingviewTradingViewResponseDoc
TradingviewDividendCalendarParams = TypedDict('TradingviewDividendCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'status': NotRequired[Literal['upcoming', 'recent']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEarningsCalendarResponse = ModelTradingviewTradingViewResponseDoc
TradingviewEarningsCalendarParams = TypedDict('TradingviewEarningsCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'status': NotRequired[Literal['upcoming', 'reported']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEconomicCalendarResponse = ModelTradingviewTradingViewResponseDoc
TradingviewEconomicCalendarParams = TypedDict('TradingviewEconomicCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'countries': NotRequired[str],
    'min_importance': NotRequired[Literal[-1, 0, 1]],
}, total=False)

TradingviewEconomicCalendarCountriesResponse = ModelTradingviewTradingViewResponseDoc
TradingviewEconomicCalendarCountriesParams = TypedDict('TradingviewEconomicCalendarCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TradingviewEconomicIndicatorsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewEconomicIndicatorsParams = TypedDict('TradingviewEconomicIndicatorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

TradingviewExchangesResponse = ModelTradingviewTradingViewResponseDoc
TradingviewExchangesParams = TypedDict('TradingviewExchangesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TradingviewHistoryResponse = ModelTradingviewTradingViewResponseDoc
TradingviewHistoryParams = TypedDict('TradingviewHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '3', '5', '15', '30', '45', '60', '120', '180', '240', '1D', '1W', '1M', '3M', '6M', '12M']],
    'bars': NotRequired[int],
    'adjustment': NotRequired[Literal['splits', 'dividends']],
    'session': NotRequired[Literal['regular', 'extended']],
}, total=False)

TradingviewIdeasResponse = ModelTradingviewTradingViewResponseDoc
TradingviewIdeasParams = TypedDict('TradingviewIdeasParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': NotRequired[str],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['trade', 'education']],
    'video': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

TradingviewIdeaResponse = ModelTradingviewTradingViewResponseDoc
TradingviewIdeaParams = TypedDict('TradingviewIdeaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TradingviewIdeaTagsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewIdeaTagsParams = TypedDict('TradingviewIdeaTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TradingviewIpoCalendarResponse = ModelTradingviewTradingViewResponseDoc
TradingviewIpoCalendarParams = TypedDict('TradingviewIpoCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewMarketListResponse = ModelTradingviewTradingViewResponseDoc
TradingviewMarketListParams = TypedDict('TradingviewMarketListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': Required[str],
    'list': Required[str],
}, total=False)

TradingviewMarketListsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewMarketListsParams = TypedDict('TradingviewMarketListsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': NotRequired[str],
}, total=False)

TradingviewMindsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewMindsParams = TypedDict('TradingviewMindsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

TradingviewNewsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewNewsParams = TypedDict('TradingviewNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'symbol': NotRequired[str],
    'market': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[str],
    'corporate_activity': NotRequired[str],
    'economic_category': NotRequired[str],
    'crypto_topic': NotRequired[str],
    'provider': NotRequired[str],
    'priority': NotRequired[str],
}, total=False)

TradingviewNewsFiltersResponse = ModelTradingviewTradingViewResponseDoc
TradingviewNewsFiltersParams = TypedDict('TradingviewNewsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsStoryResponse = ModelTradingviewTradingViewResponseDoc
TradingviewNewsStoryParams = TypedDict('TradingviewNewsStoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewOptionChainResponse = ModelTradingviewTradingViewResponseDoc
TradingviewOptionChainParams = TypedDict('TradingviewOptionChainParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'expiration': Required[str],
    'type': NotRequired[Literal['call', 'put']],
    'root': NotRequired[str],
}, total=False)

TradingviewOptionExpirationsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewOptionExpirationsParams = TypedDict('TradingviewOptionExpirationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

TradingviewScreenerResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScreenerParams = TypedDict('TradingviewScreenerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'columns': NotRequired[str],
    'filter': NotRequired[list[str]],
    'index': NotRequired[str],
    'tickers': NotRequired[str],
    'sort_by': NotRequired[str],
    'sort_order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewScreenerFieldsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScreenerFieldsParams = TypedDict('TradingviewScreenerFieldsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerIndicesResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScreenerIndicesParams = TypedDict('TradingviewScreenerIndicesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerMarketsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScreenerMarketsParams = TypedDict('TradingviewScreenerMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TradingviewScriptsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScriptsParams = TypedDict('TradingviewScriptsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['indicators', 'strategies', 'libraries']],
    'access': NotRequired[Literal['open', 'all']],
    'page': NotRequired[int],
}, total=False)

TradingviewScriptResponse = ModelTradingviewTradingViewResponseDoc
TradingviewScriptParams = TypedDict('TradingviewScriptParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TradingviewSearchResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSearchParams = TypedDict('TradingviewSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['stocks', 'funds', 'futures', 'forex', 'cfd', 'crypto', 'index', 'bond', 'economic', 'options']],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'offset': NotRequired[int],
    'exchange': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[Literal['Commercial Services', 'Communications', 'Consumer Durables', 'Consumer Non-Durables', 'Consumer Services', 'Distribution Services', 'Electronic Technology', 'Energy Minerals', 'Finance', 'Government', 'Health Services', 'Health Technology', 'Industrial Services', 'Miscellaneous', 'Non-Energy Minerals', 'Process Industries', 'Producer Manufacturing', 'Retail Trade', 'Technology Services', 'Transportation', 'Utilities']],
    'economic_category': NotRequired[Literal['gdp', 'labor', 'prices', 'health', 'money', 'trade', 'government', 'business', 'consumer', 'housing', 'taxes']],
    'centralization': NotRequired[Literal['cex', 'dex']],
    'has_options': NotRequired[bool],
}, total=False)

TradingviewSymbolResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolParams = TypedDict('TradingviewSymbolParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'fields': NotRequired[str],
}, total=False)

TradingviewSymbolDocumentsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolDocumentsParams = TypedDict('TradingviewSymbolDocumentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolFinancialsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolFinancialsParams = TypedDict('TradingviewSymbolFinancialsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income_statement', 'balance_sheet', 'cash_flow', 'statistics', 'earnings']],
    'period': NotRequired[Literal['annual', 'quarterly']],
}, total=False)

TradingviewSymbolForecastResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolForecastParams = TypedDict('TradingviewSymbolForecastParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolRelatedResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolRelatedParams = TypedDict('TradingviewSymbolRelatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'kind': Required[Literal['bonds', 'etfs', 'contracts']],
}, total=False)

TradingviewSymbolTechnicalsResponse = ModelTradingviewTradingViewResponseDoc
TradingviewSymbolTechnicalsParams = TypedDict('TradingviewSymbolTechnicalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '5', '15', '30', '60', '120', '240', '1D', '1W', '1M']],
}, total=False)

TradingviewUserResponse = ModelTradingviewTradingViewResponseDoc
TradingviewUserParams = TypedDict('TradingviewUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

TradingviewYieldCurveResponse = ModelTradingviewTradingViewResponseDoc
TradingviewYieldCurveParams = TypedDict('TradingviewYieldCurveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

TradingviewYieldCurveCountriesResponse = ModelTradingviewTradingViewResponseDoc
TradingviewYieldCurveCountriesParams = TypedDict('TradingviewYieldCurveCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class TradingviewGroup:
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersStreamParams]) -> BinaryIO: ...
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersTextResponseParams]) -> str: ...
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersDefaultParams]) -> TradingviewBrokersResponse: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerStreamParams]) -> BinaryIO: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerTextResponseParams]) -> str: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerDefaultParams]) -> TradingviewBrokerResponse: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarTextResponseParams]) -> str: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarDefaultParams]) -> TradingviewDividendCalendarResponse: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarTextResponseParams]) -> str: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarDefaultParams]) -> TradingviewEarningsCalendarResponse: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarTextResponseParams]) -> str: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarDefaultParams]) -> TradingviewEconomicCalendarResponse: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesTextResponseParams]) -> str: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesDefaultParams]) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsStreamParams]) -> BinaryIO: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsTextResponseParams]) -> str: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsDefaultParams]) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesStreamParams]) -> BinaryIO: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesTextResponseParams]) -> str: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesDefaultParams]) -> TradingviewExchangesResponse: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryTextResponseParams]) -> str: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryDefaultParams]) -> TradingviewHistoryResponse: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasStreamParams]) -> BinaryIO: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasTextResponseParams]) -> str: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasDefaultParams]) -> TradingviewIdeasResponse: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaStreamParams]) -> BinaryIO: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaTextResponseParams]) -> str: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaDefaultParams]) -> TradingviewIdeaResponse: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsStreamParams]) -> BinaryIO: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsTextResponseParams]) -> str: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsDefaultParams]) -> TradingviewIdeaTagsResponse: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarTextResponseParams]) -> str: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarDefaultParams]) -> TradingviewIpoCalendarResponse: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListStreamParams]) -> BinaryIO: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListTextResponseParams]) -> str: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListDefaultParams]) -> TradingviewMarketListResponse: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsStreamParams]) -> BinaryIO: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsTextResponseParams]) -> str: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsDefaultParams]) -> TradingviewMarketListsResponse: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsStreamParams]) -> BinaryIO: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsTextResponseParams]) -> str: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsDefaultParams]) -> TradingviewMindsResponse: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsDefaultParams]) -> TradingviewNewsResponse: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersTextResponseParams]) -> str: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersDefaultParams]) -> TradingviewNewsFiltersResponse: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryStreamParams]) -> BinaryIO: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryTextResponseParams]) -> str: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryDefaultParams]) -> TradingviewNewsStoryResponse: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainStreamParams]) -> BinaryIO: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainTextResponseParams]) -> str: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainDefaultParams]) -> TradingviewOptionChainResponse: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsStreamParams]) -> BinaryIO: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsTextResponseParams]) -> str: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsDefaultParams]) -> TradingviewOptionExpirationsResponse: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerStreamParams]) -> BinaryIO: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerTextResponseParams]) -> str: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerDefaultParams]) -> TradingviewScreenerResponse: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsStreamParams]) -> BinaryIO: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsTextResponseParams]) -> str: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsDefaultParams]) -> TradingviewScreenerFieldsResponse: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesStreamParams]) -> BinaryIO: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesTextResponseParams]) -> str: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesDefaultParams]) -> TradingviewScreenerIndicesResponse: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsTextResponseParams]) -> str: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsDefaultParams]) -> TradingviewScreenerMarketsResponse: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsStreamParams]) -> BinaryIO: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsTextResponseParams]) -> str: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsDefaultParams]) -> TradingviewScriptsResponse: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptStreamParams]) -> BinaryIO: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptTextResponseParams]) -> str: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptDefaultParams]) -> TradingviewScriptResponse: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchDefaultParams]) -> TradingviewSearchResponse: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolStreamParams]) -> BinaryIO: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolTextResponseParams]) -> str: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolDefaultParams]) -> TradingviewSymbolResponse: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsTextResponseParams]) -> str: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsDefaultParams]) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsTextResponseParams]) -> str: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsDefaultParams]) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastTextResponseParams]) -> str: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastDefaultParams]) -> TradingviewSymbolForecastResponse: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedTextResponseParams]) -> str: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedDefaultParams]) -> TradingviewSymbolRelatedResponse: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsTextResponseParams]) -> str: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsDefaultParams]) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserDefaultParams]) -> TradingviewUserResponse: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveStreamParams]) -> BinaryIO: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveTextResponseParams]) -> str: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveDefaultParams]) -> TradingviewYieldCurveResponse: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesTextResponseParams]) -> str: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesDefaultParams]) -> TradingviewYieldCurveCountriesResponse: ...

OperationId = Literal[
    'tradingview-brokers',
    'tradingview-broker',
    'tradingview-dividend-calendar',
    'tradingview-earnings-calendar',
    'tradingview-economic-calendar',
    'tradingview-economic-calendar-countries',
    'tradingview-economic-indicators',
    'tradingview-exchanges',
    'tradingview-history',
    'tradingview-ideas',
    'tradingview-idea',
    'tradingview-idea-tags',
    'tradingview-ipo-calendar',
    'tradingview-market-list',
    'tradingview-market-lists',
    'tradingview-minds',
    'tradingview-news',
    'tradingview-news-filters',
    'tradingview-news-story',
    'tradingview-option-chain',
    'tradingview-option-expirations',
    'tradingview-screener',
    'tradingview-screener-fields',
    'tradingview-screener-indices',
    'tradingview-screener-markets',
    'tradingview-scripts',
    'tradingview-script',
    'tradingview-search',
    'tradingview-symbol',
    'tradingview-symbol-documents',
    'tradingview-symbol-financials',
    'tradingview-symbol-forecast',
    'tradingview-symbol-related',
    'tradingview-symbol-technicals',
    'tradingview-user',
    'tradingview-yield-curve',
    'tradingview-yield-curve-countries',
]

class CrawloraClient:
    tradingview: TradingviewGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-brokers'],
        params: TradingviewBrokersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewBrokersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-broker'],
        params: TradingviewBrokerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewBrokerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-dividend-calendar'],
        params: TradingviewDividendCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewDividendCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-earnings-calendar'],
        params: TradingviewEarningsCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEarningsCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-economic-calendar'],
        params: TradingviewEconomicCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-economic-calendar-countries'],
        params: TradingviewEconomicCalendarCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-economic-indicators'],
        params: TradingviewEconomicIndicatorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-exchanges'],
        params: TradingviewExchangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewExchangesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-history'],
        params: TradingviewHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-ideas'],
        params: TradingviewIdeasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeasResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-idea'],
        params: TradingviewIdeaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-idea-tags'],
        params: TradingviewIdeaTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeaTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-ipo-calendar'],
        params: TradingviewIpoCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIpoCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-market-list'],
        params: TradingviewMarketListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMarketListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-market-lists'],
        params: TradingviewMarketListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMarketListsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-minds'],
        params: TradingviewMindsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMindsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-news'],
        params: TradingviewNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-news-filters'],
        params: TradingviewNewsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-news-story'],
        params: TradingviewNewsStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsStoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-option-chain'],
        params: TradingviewOptionChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewOptionChainResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-option-expirations'],
        params: TradingviewOptionExpirationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewOptionExpirationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-screener'],
        params: TradingviewScreenerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-screener-fields'],
        params: TradingviewScreenerFieldsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerFieldsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-screener-indices'],
        params: TradingviewScreenerIndicesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerIndicesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-screener-markets'],
        params: TradingviewScreenerMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-scripts'],
        params: TradingviewScriptsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScriptsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-script'],
        params: TradingviewScriptParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScriptResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-search'],
        params: TradingviewSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol'],
        params: TradingviewSymbolParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol-documents'],
        params: TradingviewSymbolDocumentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol-financials'],
        params: TradingviewSymbolFinancialsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol-forecast'],
        params: TradingviewSymbolForecastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolForecastResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol-related'],
        params: TradingviewSymbolRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolRelatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-symbol-technicals'],
        params: TradingviewSymbolTechnicalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-user'],
        params: TradingviewUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-yield-curve'],
        params: TradingviewYieldCurveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewYieldCurveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tradingview-yield-curve-countries'],
        params: TradingviewYieldCurveCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewYieldCurveCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-brokers'],
        params: TradingviewBrokersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewBrokersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-broker'],
        params: TradingviewBrokerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewBrokerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-dividend-calendar'],
        params: TradingviewDividendCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewDividendCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-earnings-calendar'],
        params: TradingviewEarningsCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEarningsCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-economic-calendar'],
        params: TradingviewEconomicCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-economic-calendar-countries'],
        params: TradingviewEconomicCalendarCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-economic-indicators'],
        params: TradingviewEconomicIndicatorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-exchanges'],
        params: TradingviewExchangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewExchangesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-history'],
        params: TradingviewHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-ideas'],
        params: TradingviewIdeasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeasResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-idea'],
        params: TradingviewIdeaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-idea-tags'],
        params: TradingviewIdeaTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIdeaTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-ipo-calendar'],
        params: TradingviewIpoCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewIpoCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-market-list'],
        params: TradingviewMarketListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMarketListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-market-lists'],
        params: TradingviewMarketListsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMarketListsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-minds'],
        params: TradingviewMindsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewMindsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-news'],
        params: TradingviewNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-news-filters'],
        params: TradingviewNewsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-news-story'],
        params: TradingviewNewsStoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewNewsStoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-option-chain'],
        params: TradingviewOptionChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewOptionChainResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-option-expirations'],
        params: TradingviewOptionExpirationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewOptionExpirationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-screener'],
        params: TradingviewScreenerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-screener-fields'],
        params: TradingviewScreenerFieldsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerFieldsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-screener-indices'],
        params: TradingviewScreenerIndicesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerIndicesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-screener-markets'],
        params: TradingviewScreenerMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScreenerMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-scripts'],
        params: TradingviewScriptsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScriptsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-script'],
        params: TradingviewScriptParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewScriptResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-search'],
        params: TradingviewSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol'],
        params: TradingviewSymbolParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol-documents'],
        params: TradingviewSymbolDocumentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol-financials'],
        params: TradingviewSymbolFinancialsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol-forecast'],
        params: TradingviewSymbolForecastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolForecastResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol-related'],
        params: TradingviewSymbolRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolRelatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-symbol-technicals'],
        params: TradingviewSymbolTechnicalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-user'],
        params: TradingviewUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-yield-curve'],
        params: TradingviewYieldCurveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewYieldCurveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tradingview-yield-curve-countries'],
        params: TradingviewYieldCurveCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TradingviewYieldCurveCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TradingViewClient(CrawloraClient):
    def __enter__(self) -> TradingViewClient: ...
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersStreamParams]) -> BinaryIO: ...
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersTextResponseParams]) -> str: ...
    @overload
    def brokers(self, **params: Unpack[TradingviewBrokersDefaultParams]) -> TradingviewBrokersResponse: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerStreamParams]) -> BinaryIO: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerTextResponseParams]) -> str: ...
    @overload
    def broker(self, **params: Unpack[TradingviewBrokerDefaultParams]) -> TradingviewBrokerResponse: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarTextResponseParams]) -> str: ...
    @overload
    def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarDefaultParams]) -> TradingviewDividendCalendarResponse: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarTextResponseParams]) -> str: ...
    @overload
    def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarDefaultParams]) -> TradingviewEarningsCalendarResponse: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarTextResponseParams]) -> str: ...
    @overload
    def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarDefaultParams]) -> TradingviewEconomicCalendarResponse: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesTextResponseParams]) -> str: ...
    @overload
    def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesDefaultParams]) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsStreamParams]) -> BinaryIO: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsTextResponseParams]) -> str: ...
    @overload
    def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsDefaultParams]) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesStreamParams]) -> BinaryIO: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesTextResponseParams]) -> str: ...
    @overload
    def exchanges(self, **params: Unpack[TradingviewExchangesDefaultParams]) -> TradingviewExchangesResponse: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryTextResponseParams]) -> str: ...
    @overload
    def history(self, **params: Unpack[TradingviewHistoryDefaultParams]) -> TradingviewHistoryResponse: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasStreamParams]) -> BinaryIO: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasTextResponseParams]) -> str: ...
    @overload
    def ideas(self, **params: Unpack[TradingviewIdeasDefaultParams]) -> TradingviewIdeasResponse: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaStreamParams]) -> BinaryIO: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaTextResponseParams]) -> str: ...
    @overload
    def idea(self, **params: Unpack[TradingviewIdeaDefaultParams]) -> TradingviewIdeaResponse: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsStreamParams]) -> BinaryIO: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsTextResponseParams]) -> str: ...
    @overload
    def idea_tags(self, **params: Unpack[TradingviewIdeaTagsDefaultParams]) -> TradingviewIdeaTagsResponse: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarTextResponseParams]) -> str: ...
    @overload
    def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarDefaultParams]) -> TradingviewIpoCalendarResponse: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListStreamParams]) -> BinaryIO: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListTextResponseParams]) -> str: ...
    @overload
    def market_list(self, **params: Unpack[TradingviewMarketListDefaultParams]) -> TradingviewMarketListResponse: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsStreamParams]) -> BinaryIO: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsTextResponseParams]) -> str: ...
    @overload
    def market_lists(self, **params: Unpack[TradingviewMarketListsDefaultParams]) -> TradingviewMarketListsResponse: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsStreamParams]) -> BinaryIO: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsTextResponseParams]) -> str: ...
    @overload
    def minds(self, **params: Unpack[TradingviewMindsDefaultParams]) -> TradingviewMindsResponse: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[TradingviewNewsDefaultParams]) -> TradingviewNewsResponse: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersTextResponseParams]) -> str: ...
    @overload
    def news_filters(self, **params: Unpack[TradingviewNewsFiltersDefaultParams]) -> TradingviewNewsFiltersResponse: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryStreamParams]) -> BinaryIO: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryTextResponseParams]) -> str: ...
    @overload
    def news_story(self, **params: Unpack[TradingviewNewsStoryDefaultParams]) -> TradingviewNewsStoryResponse: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainStreamParams]) -> BinaryIO: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainTextResponseParams]) -> str: ...
    @overload
    def option_chain(self, **params: Unpack[TradingviewOptionChainDefaultParams]) -> TradingviewOptionChainResponse: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsStreamParams]) -> BinaryIO: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsTextResponseParams]) -> str: ...
    @overload
    def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsDefaultParams]) -> TradingviewOptionExpirationsResponse: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerStreamParams]) -> BinaryIO: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerTextResponseParams]) -> str: ...
    @overload
    def screener(self, **params: Unpack[TradingviewScreenerDefaultParams]) -> TradingviewScreenerResponse: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsStreamParams]) -> BinaryIO: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsTextResponseParams]) -> str: ...
    @overload
    def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsDefaultParams]) -> TradingviewScreenerFieldsResponse: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesStreamParams]) -> BinaryIO: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesTextResponseParams]) -> str: ...
    @overload
    def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesDefaultParams]) -> TradingviewScreenerIndicesResponse: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsTextResponseParams]) -> str: ...
    @overload
    def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsDefaultParams]) -> TradingviewScreenerMarketsResponse: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsStreamParams]) -> BinaryIO: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsTextResponseParams]) -> str: ...
    @overload
    def scripts(self, **params: Unpack[TradingviewScriptsDefaultParams]) -> TradingviewScriptsResponse: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptStreamParams]) -> BinaryIO: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptTextResponseParams]) -> str: ...
    @overload
    def script(self, **params: Unpack[TradingviewScriptDefaultParams]) -> TradingviewScriptResponse: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TradingviewSearchDefaultParams]) -> TradingviewSearchResponse: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolStreamParams]) -> BinaryIO: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolTextResponseParams]) -> str: ...
    @overload
    def symbol(self, **params: Unpack[TradingviewSymbolDefaultParams]) -> TradingviewSymbolResponse: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsTextResponseParams]) -> str: ...
    @overload
    def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsDefaultParams]) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsTextResponseParams]) -> str: ...
    @overload
    def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsDefaultParams]) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastTextResponseParams]) -> str: ...
    @overload
    def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastDefaultParams]) -> TradingviewSymbolForecastResponse: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedTextResponseParams]) -> str: ...
    @overload
    def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedDefaultParams]) -> TradingviewSymbolRelatedResponse: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsStreamParams]) -> BinaryIO: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsTextResponseParams]) -> str: ...
    @overload
    def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsDefaultParams]) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[TradingviewUserDefaultParams]) -> TradingviewUserResponse: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveStreamParams]) -> BinaryIO: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveTextResponseParams]) -> str: ...
    @overload
    def yield_curve(self, **params: Unpack[TradingviewYieldCurveDefaultParams]) -> TradingviewYieldCurveResponse: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesTextResponseParams]) -> str: ...
    @overload
    def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesDefaultParams]) -> TradingviewYieldCurveCountriesResponse: ...

class AsyncTradingViewClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTradingViewClient: ...
    tradingview: _AsyncTradingviewGroup
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersStreamParams]) -> BinaryIO: ...
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersTextResponseParams]) -> str: ...
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersDefaultParams]) -> TradingviewBrokersResponse: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerStreamParams]) -> BinaryIO: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerTextResponseParams]) -> str: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerDefaultParams]) -> TradingviewBrokerResponse: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarTextResponseParams]) -> str: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarDefaultParams]) -> TradingviewDividendCalendarResponse: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarTextResponseParams]) -> str: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarDefaultParams]) -> TradingviewEarningsCalendarResponse: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarTextResponseParams]) -> str: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarDefaultParams]) -> TradingviewEconomicCalendarResponse: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesTextResponseParams]) -> str: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesDefaultParams]) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsTextResponseParams]) -> str: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsDefaultParams]) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesStreamParams]) -> BinaryIO: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesTextResponseParams]) -> str: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesDefaultParams]) -> TradingviewExchangesResponse: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryTextResponseParams]) -> str: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryDefaultParams]) -> TradingviewHistoryResponse: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasStreamParams]) -> BinaryIO: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasTextResponseParams]) -> str: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasDefaultParams]) -> TradingviewIdeasResponse: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaStreamParams]) -> BinaryIO: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaTextResponseParams]) -> str: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaDefaultParams]) -> TradingviewIdeaResponse: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsTextResponseParams]) -> str: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsDefaultParams]) -> TradingviewIdeaTagsResponse: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarTextResponseParams]) -> str: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarDefaultParams]) -> TradingviewIpoCalendarResponse: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListStreamParams]) -> BinaryIO: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListTextResponseParams]) -> str: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListDefaultParams]) -> TradingviewMarketListResponse: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsTextResponseParams]) -> str: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsDefaultParams]) -> TradingviewMarketListsResponse: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsStreamParams]) -> BinaryIO: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsTextResponseParams]) -> str: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsDefaultParams]) -> TradingviewMindsResponse: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsDefaultParams]) -> TradingviewNewsResponse: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersTextResponseParams]) -> str: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersDefaultParams]) -> TradingviewNewsFiltersResponse: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryTextResponseParams]) -> str: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryDefaultParams]) -> TradingviewNewsStoryResponse: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainStreamParams]) -> BinaryIO: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainTextResponseParams]) -> str: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainDefaultParams]) -> TradingviewOptionChainResponse: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsStreamParams]) -> BinaryIO: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsTextResponseParams]) -> str: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsDefaultParams]) -> TradingviewOptionExpirationsResponse: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerStreamParams]) -> BinaryIO: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerTextResponseParams]) -> str: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerDefaultParams]) -> TradingviewScreenerResponse: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsTextResponseParams]) -> str: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsDefaultParams]) -> TradingviewScreenerFieldsResponse: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesTextResponseParams]) -> str: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesDefaultParams]) -> TradingviewScreenerIndicesResponse: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsTextResponseParams]) -> str: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsDefaultParams]) -> TradingviewScreenerMarketsResponse: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsStreamParams]) -> BinaryIO: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsTextResponseParams]) -> str: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsDefaultParams]) -> TradingviewScriptsResponse: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptStreamParams]) -> BinaryIO: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptTextResponseParams]) -> str: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptDefaultParams]) -> TradingviewScriptResponse: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchDefaultParams]) -> TradingviewSearchResponse: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolTextResponseParams]) -> str: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolDefaultParams]) -> TradingviewSymbolResponse: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsTextResponseParams]) -> str: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsDefaultParams]) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsTextResponseParams]) -> str: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsDefaultParams]) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastTextResponseParams]) -> str: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastDefaultParams]) -> TradingviewSymbolForecastResponse: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedTextResponseParams]) -> str: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedDefaultParams]) -> TradingviewSymbolRelatedResponse: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsTextResponseParams]) -> str: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsDefaultParams]) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserDefaultParams]) -> TradingviewUserResponse: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveStreamParams]) -> BinaryIO: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveTextResponseParams]) -> str: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveDefaultParams]) -> TradingviewYieldCurveResponse: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesTextResponseParams]) -> str: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesDefaultParams]) -> TradingviewYieldCurveCountriesResponse: ...

class _AsyncTradingviewGroup:
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersStreamParams]) -> BinaryIO: ...
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersTextResponseParams]) -> str: ...
    @overload
    async def brokers(self, **params: Unpack[TradingviewBrokersDefaultParams]) -> TradingviewBrokersResponse: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerStreamParams]) -> BinaryIO: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerTextResponseParams]) -> str: ...
    @overload
    async def broker(self, **params: Unpack[TradingviewBrokerDefaultParams]) -> TradingviewBrokerResponse: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarTextResponseParams]) -> str: ...
    @overload
    async def dividend_calendar(self, **params: Unpack[TradingviewDividendCalendarDefaultParams]) -> TradingviewDividendCalendarResponse: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarTextResponseParams]) -> str: ...
    @overload
    async def earnings_calendar(self, **params: Unpack[TradingviewEarningsCalendarDefaultParams]) -> TradingviewEarningsCalendarResponse: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarTextResponseParams]) -> str: ...
    @overload
    async def economic_calendar(self, **params: Unpack[TradingviewEconomicCalendarDefaultParams]) -> TradingviewEconomicCalendarResponse: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesTextResponseParams]) -> str: ...
    @overload
    async def economic_calendar_countries(self, **params: Unpack[TradingviewEconomicCalendarCountriesDefaultParams]) -> TradingviewEconomicCalendarCountriesResponse: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsStreamParams]) -> BinaryIO: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsTextResponseParams]) -> str: ...
    @overload
    async def economic_indicators(self, **params: Unpack[TradingviewEconomicIndicatorsDefaultParams]) -> TradingviewEconomicIndicatorsResponse: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesStreamParams]) -> BinaryIO: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesTextResponseParams]) -> str: ...
    @overload
    async def exchanges(self, **params: Unpack[TradingviewExchangesDefaultParams]) -> TradingviewExchangesResponse: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryTextResponseParams]) -> str: ...
    @overload
    async def history(self, **params: Unpack[TradingviewHistoryDefaultParams]) -> TradingviewHistoryResponse: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasStreamParams]) -> BinaryIO: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasTextResponseParams]) -> str: ...
    @overload
    async def ideas(self, **params: Unpack[TradingviewIdeasDefaultParams]) -> TradingviewIdeasResponse: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaStreamParams]) -> BinaryIO: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaTextResponseParams]) -> str: ...
    @overload
    async def idea(self, **params: Unpack[TradingviewIdeaDefaultParams]) -> TradingviewIdeaResponse: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsTextResponseParams]) -> str: ...
    @overload
    async def idea_tags(self, **params: Unpack[TradingviewIdeaTagsDefaultParams]) -> TradingviewIdeaTagsResponse: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarTextResponseParams]) -> str: ...
    @overload
    async def ipo_calendar(self, **params: Unpack[TradingviewIpoCalendarDefaultParams]) -> TradingviewIpoCalendarResponse: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListStreamParams]) -> BinaryIO: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListTextResponseParams]) -> str: ...
    @overload
    async def market_list(self, **params: Unpack[TradingviewMarketListDefaultParams]) -> TradingviewMarketListResponse: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsStreamParams]) -> BinaryIO: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsTextResponseParams]) -> str: ...
    @overload
    async def market_lists(self, **params: Unpack[TradingviewMarketListsDefaultParams]) -> TradingviewMarketListsResponse: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsStreamParams]) -> BinaryIO: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsTextResponseParams]) -> str: ...
    @overload
    async def minds(self, **params: Unpack[TradingviewMindsDefaultParams]) -> TradingviewMindsResponse: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[TradingviewNewsDefaultParams]) -> TradingviewNewsResponse: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersTextResponseParams]) -> str: ...
    @overload
    async def news_filters(self, **params: Unpack[TradingviewNewsFiltersDefaultParams]) -> TradingviewNewsFiltersResponse: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryStreamParams]) -> BinaryIO: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryTextResponseParams]) -> str: ...
    @overload
    async def news_story(self, **params: Unpack[TradingviewNewsStoryDefaultParams]) -> TradingviewNewsStoryResponse: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainStreamParams]) -> BinaryIO: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainTextResponseParams]) -> str: ...
    @overload
    async def option_chain(self, **params: Unpack[TradingviewOptionChainDefaultParams]) -> TradingviewOptionChainResponse: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsStreamParams]) -> BinaryIO: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsTextResponseParams]) -> str: ...
    @overload
    async def option_expirations(self, **params: Unpack[TradingviewOptionExpirationsDefaultParams]) -> TradingviewOptionExpirationsResponse: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerStreamParams]) -> BinaryIO: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerTextResponseParams]) -> str: ...
    @overload
    async def screener(self, **params: Unpack[TradingviewScreenerDefaultParams]) -> TradingviewScreenerResponse: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsTextResponseParams]) -> str: ...
    @overload
    async def screener_fields(self, **params: Unpack[TradingviewScreenerFieldsDefaultParams]) -> TradingviewScreenerFieldsResponse: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesTextResponseParams]) -> str: ...
    @overload
    async def screener_indices(self, **params: Unpack[TradingviewScreenerIndicesDefaultParams]) -> TradingviewScreenerIndicesResponse: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsTextResponseParams]) -> str: ...
    @overload
    async def screener_markets(self, **params: Unpack[TradingviewScreenerMarketsDefaultParams]) -> TradingviewScreenerMarketsResponse: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsStreamParams]) -> BinaryIO: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsTextResponseParams]) -> str: ...
    @overload
    async def scripts(self, **params: Unpack[TradingviewScriptsDefaultParams]) -> TradingviewScriptsResponse: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptStreamParams]) -> BinaryIO: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptTextResponseParams]) -> str: ...
    @overload
    async def script(self, **params: Unpack[TradingviewScriptDefaultParams]) -> TradingviewScriptResponse: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TradingviewSearchDefaultParams]) -> TradingviewSearchResponse: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolTextResponseParams]) -> str: ...
    @overload
    async def symbol(self, **params: Unpack[TradingviewSymbolDefaultParams]) -> TradingviewSymbolResponse: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsTextResponseParams]) -> str: ...
    @overload
    async def symbol_documents(self, **params: Unpack[TradingviewSymbolDocumentsDefaultParams]) -> TradingviewSymbolDocumentsResponse: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsTextResponseParams]) -> str: ...
    @overload
    async def symbol_financials(self, **params: Unpack[TradingviewSymbolFinancialsDefaultParams]) -> TradingviewSymbolFinancialsResponse: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastTextResponseParams]) -> str: ...
    @overload
    async def symbol_forecast(self, **params: Unpack[TradingviewSymbolForecastDefaultParams]) -> TradingviewSymbolForecastResponse: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedTextResponseParams]) -> str: ...
    @overload
    async def symbol_related(self, **params: Unpack[TradingviewSymbolRelatedDefaultParams]) -> TradingviewSymbolRelatedResponse: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsStreamParams]) -> BinaryIO: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsTextResponseParams]) -> str: ...
    @overload
    async def symbol_technicals(self, **params: Unpack[TradingviewSymbolTechnicalsDefaultParams]) -> TradingviewSymbolTechnicalsResponse: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[TradingviewUserDefaultParams]) -> TradingviewUserResponse: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveStreamParams]) -> BinaryIO: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveTextResponseParams]) -> str: ...
    @overload
    async def yield_curve(self, **params: Unpack[TradingviewYieldCurveDefaultParams]) -> TradingviewYieldCurveResponse: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesTextResponseParams]) -> str: ...
    @overload
    async def yield_curve_countries(self, **params: Unpack[TradingviewYieldCurveCountriesDefaultParams]) -> TradingviewYieldCurveCountriesResponse: ...

TradingviewBrokersDefaultParams = TypedDict('TradingviewBrokersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
    'type': NotRequired[Literal['stock', 'etf', 'options', 'futures', 'forex', 'crypto', 'cfd', 'spread_bets']],
    'with_open_account': NotRequired[bool],
}, total=False)

TradingviewBrokersTextResponseParams = TypedDict('TradingviewBrokersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
    'type': NotRequired[Literal['stock', 'etf', 'options', 'futures', 'forex', 'crypto', 'cfd', 'spread_bets']],
    'with_open_account': NotRequired[bool],
}, total=False)

TradingviewBrokersStreamParams = TypedDict('TradingviewBrokersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
    'type': NotRequired[Literal['stock', 'etf', 'options', 'futures', 'forex', 'crypto', 'cfd', 'spread_bets']],
    'with_open_account': NotRequired[bool],
}, total=False)

TradingviewBrokerDefaultParams = TypedDict('TradingviewBrokerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'country': NotRequired[str],
}, total=False)

TradingviewBrokerTextResponseParams = TypedDict('TradingviewBrokerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'country': NotRequired[str],
}, total=False)

TradingviewBrokerStreamParams = TypedDict('TradingviewBrokerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'country': NotRequired[str],
}, total=False)

TradingviewDividendCalendarDefaultParams = TypedDict('TradingviewDividendCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'status': NotRequired[Literal['upcoming', 'recent']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewDividendCalendarTextResponseParams = TypedDict('TradingviewDividendCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'status': NotRequired[Literal['upcoming', 'recent']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewDividendCalendarStreamParams = TypedDict('TradingviewDividendCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'status': NotRequired[Literal['upcoming', 'recent']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEarningsCalendarDefaultParams = TypedDict('TradingviewEarningsCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'status': NotRequired[Literal['upcoming', 'reported']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEarningsCalendarTextResponseParams = TypedDict('TradingviewEarningsCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'status': NotRequired[Literal['upcoming', 'reported']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEarningsCalendarStreamParams = TypedDict('TradingviewEarningsCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'status': NotRequired[Literal['upcoming', 'reported']],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewEconomicCalendarDefaultParams = TypedDict('TradingviewEconomicCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'countries': NotRequired[str],
    'min_importance': NotRequired[Literal[-1, 0, 1]],
}, total=False)

TradingviewEconomicCalendarTextResponseParams = TypedDict('TradingviewEconomicCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'countries': NotRequired[str],
    'min_importance': NotRequired[Literal[-1, 0, 1]],
}, total=False)

TradingviewEconomicCalendarStreamParams = TypedDict('TradingviewEconomicCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'countries': NotRequired[str],
    'min_importance': NotRequired[Literal[-1, 0, 1]],
}, total=False)

TradingviewEconomicCalendarCountriesDefaultParams = TypedDict('TradingviewEconomicCalendarCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TradingviewEconomicCalendarCountriesTextResponseParams = TypedDict('TradingviewEconomicCalendarCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TradingviewEconomicCalendarCountriesStreamParams = TypedDict('TradingviewEconomicCalendarCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TradingviewEconomicIndicatorsDefaultParams = TypedDict('TradingviewEconomicIndicatorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

TradingviewEconomicIndicatorsTextResponseParams = TypedDict('TradingviewEconomicIndicatorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

TradingviewEconomicIndicatorsStreamParams = TypedDict('TradingviewEconomicIndicatorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

TradingviewExchangesDefaultParams = TypedDict('TradingviewExchangesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TradingviewExchangesTextResponseParams = TypedDict('TradingviewExchangesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TradingviewExchangesStreamParams = TypedDict('TradingviewExchangesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TradingviewHistoryDefaultParams = TypedDict('TradingviewHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '3', '5', '15', '30', '45', '60', '120', '180', '240', '1D', '1W', '1M', '3M', '6M', '12M']],
    'bars': NotRequired[int],
    'adjustment': NotRequired[Literal['splits', 'dividends']],
    'session': NotRequired[Literal['regular', 'extended']],
}, total=False)

TradingviewHistoryTextResponseParams = TypedDict('TradingviewHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '3', '5', '15', '30', '45', '60', '120', '180', '240', '1D', '1W', '1M', '3M', '6M', '12M']],
    'bars': NotRequired[int],
    'adjustment': NotRequired[Literal['splits', 'dividends']],
    'session': NotRequired[Literal['regular', 'extended']],
}, total=False)

TradingviewHistoryStreamParams = TypedDict('TradingviewHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '3', '5', '15', '30', '45', '60', '120', '180', '240', '1D', '1W', '1M', '3M', '6M', '12M']],
    'bars': NotRequired[int],
    'adjustment': NotRequired[Literal['splits', 'dividends']],
    'session': NotRequired[Literal['regular', 'extended']],
}, total=False)

TradingviewIdeasDefaultParams = TypedDict('TradingviewIdeasDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': NotRequired[str],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['trade', 'education']],
    'video': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

TradingviewIdeasTextResponseParams = TypedDict('TradingviewIdeasTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': NotRequired[str],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['trade', 'education']],
    'video': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

TradingviewIdeasStreamParams = TypedDict('TradingviewIdeasStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': NotRequired[str],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['trade', 'education']],
    'video': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

TradingviewIdeaDefaultParams = TypedDict('TradingviewIdeaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TradingviewIdeaTextResponseParams = TypedDict('TradingviewIdeaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TradingviewIdeaStreamParams = TypedDict('TradingviewIdeaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TradingviewIdeaTagsDefaultParams = TypedDict('TradingviewIdeaTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TradingviewIdeaTagsTextResponseParams = TypedDict('TradingviewIdeaTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TradingviewIdeaTagsStreamParams = TypedDict('TradingviewIdeaTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TradingviewIpoCalendarDefaultParams = TypedDict('TradingviewIpoCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewIpoCalendarTextResponseParams = TypedDict('TradingviewIpoCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewIpoCalendarStreamParams = TypedDict('TradingviewIpoCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewMarketListDefaultParams = TypedDict('TradingviewMarketListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': Required[str],
    'list': Required[str],
}, total=False)

TradingviewMarketListTextResponseParams = TypedDict('TradingviewMarketListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': Required[str],
    'list': Required[str],
}, total=False)

TradingviewMarketListStreamParams = TypedDict('TradingviewMarketListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': Required[str],
    'list': Required[str],
}, total=False)

TradingviewMarketListsDefaultParams = TypedDict('TradingviewMarketListsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': NotRequired[str],
}, total=False)

TradingviewMarketListsTextResponseParams = TypedDict('TradingviewMarketListsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': NotRequired[str],
}, total=False)

TradingviewMarketListsStreamParams = TypedDict('TradingviewMarketListsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': NotRequired[str],
}, total=False)

TradingviewMindsDefaultParams = TypedDict('TradingviewMindsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

TradingviewMindsTextResponseParams = TypedDict('TradingviewMindsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

TradingviewMindsStreamParams = TypedDict('TradingviewMindsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

TradingviewNewsDefaultParams = TypedDict('TradingviewNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'symbol': NotRequired[str],
    'market': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[str],
    'corporate_activity': NotRequired[str],
    'economic_category': NotRequired[str],
    'crypto_topic': NotRequired[str],
    'provider': NotRequired[str],
    'priority': NotRequired[str],
}, total=False)

TradingviewNewsTextResponseParams = TypedDict('TradingviewNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'symbol': NotRequired[str],
    'market': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[str],
    'corporate_activity': NotRequired[str],
    'economic_category': NotRequired[str],
    'crypto_topic': NotRequired[str],
    'provider': NotRequired[str],
    'priority': NotRequired[str],
}, total=False)

TradingviewNewsStreamParams = TypedDict('TradingviewNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'symbol': NotRequired[str],
    'market': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[str],
    'corporate_activity': NotRequired[str],
    'economic_category': NotRequired[str],
    'crypto_topic': NotRequired[str],
    'provider': NotRequired[str],
    'priority': NotRequired[str],
}, total=False)

TradingviewNewsFiltersDefaultParams = TypedDict('TradingviewNewsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsFiltersTextResponseParams = TypedDict('TradingviewNewsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsFiltersStreamParams = TypedDict('TradingviewNewsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsStoryDefaultParams = TypedDict('TradingviewNewsStoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsStoryTextResponseParams = TypedDict('TradingviewNewsStoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewNewsStoryStreamParams = TypedDict('TradingviewNewsStoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
}, total=False)

TradingviewOptionChainDefaultParams = TypedDict('TradingviewOptionChainDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'expiration': Required[str],
    'type': NotRequired[Literal['call', 'put']],
    'root': NotRequired[str],
}, total=False)

TradingviewOptionChainTextResponseParams = TypedDict('TradingviewOptionChainTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'expiration': Required[str],
    'type': NotRequired[Literal['call', 'put']],
    'root': NotRequired[str],
}, total=False)

TradingviewOptionChainStreamParams = TypedDict('TradingviewOptionChainStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'expiration': Required[str],
    'type': NotRequired[Literal['call', 'put']],
    'root': NotRequired[str],
}, total=False)

TradingviewOptionExpirationsDefaultParams = TypedDict('TradingviewOptionExpirationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

TradingviewOptionExpirationsTextResponseParams = TypedDict('TradingviewOptionExpirationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

TradingviewOptionExpirationsStreamParams = TypedDict('TradingviewOptionExpirationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

TradingviewScreenerDefaultParams = TypedDict('TradingviewScreenerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'columns': NotRequired[str],
    'filter': NotRequired[list[str]],
    'index': NotRequired[str],
    'tickers': NotRequired[str],
    'sort_by': NotRequired[str],
    'sort_order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewScreenerTextResponseParams = TypedDict('TradingviewScreenerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'columns': NotRequired[str],
    'filter': NotRequired[list[str]],
    'index': NotRequired[str],
    'tickers': NotRequired[str],
    'sort_by': NotRequired[str],
    'sort_order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewScreenerStreamParams = TypedDict('TradingviewScreenerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
    'columns': NotRequired[str],
    'filter': NotRequired[list[str]],
    'index': NotRequired[str],
    'tickers': NotRequired[str],
    'sort_by': NotRequired[str],
    'sort_order': NotRequired[Literal['asc', 'desc']],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

TradingviewScreenerFieldsDefaultParams = TypedDict('TradingviewScreenerFieldsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerFieldsTextResponseParams = TypedDict('TradingviewScreenerFieldsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerFieldsStreamParams = TypedDict('TradingviewScreenerFieldsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerIndicesDefaultParams = TypedDict('TradingviewScreenerIndicesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerIndicesTextResponseParams = TypedDict('TradingviewScreenerIndicesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerIndicesStreamParams = TypedDict('TradingviewScreenerIndicesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': NotRequired[Literal['america', 'argentina', 'australia', 'austria', 'bahrain', 'bangladesh', 'belgium', 'bulgaria', 'brazil', 'canada', 'chile', 'china', 'colombia', 'croatia', 'cyprus', 'czech', 'denmark', 'egypt', 'estonia', 'finland', 'france', 'germany', 'greece', 'hongkong', 'hungary', 'iceland', 'india', 'indonesia', 'ireland', 'israel', 'italy', 'japan', 'kenya', 'kuwait', 'latvia', 'lithuania', 'luxembourg', 'malaysia', 'mexico', 'morocco', 'netherlands', 'newzealand', 'nigeria', 'norway', 'oman', 'pakistan', 'peru', 'philippines', 'poland', 'portugal', 'qatar', 'romania', 'russia', 'ksa', 'serbia', 'singapore', 'slovakia', 'slovenia', 'rsa', 'korea', 'spain', 'srilanka', 'sweden', 'switzerland', 'taiwan', 'thailand', 'tunisia', 'turkey', 'uae', 'uk', 'venezuela', 'vietnam', 'forex', 'crypto', 'coin', 'cfd', 'bonds', 'bond', 'futures', 'global']],
}, total=False)

TradingviewScreenerMarketsDefaultParams = TypedDict('TradingviewScreenerMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TradingviewScreenerMarketsTextResponseParams = TypedDict('TradingviewScreenerMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TradingviewScreenerMarketsStreamParams = TypedDict('TradingviewScreenerMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TradingviewScriptsDefaultParams = TypedDict('TradingviewScriptsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['indicators', 'strategies', 'libraries']],
    'access': NotRequired[Literal['open', 'all']],
    'page': NotRequired[int],
}, total=False)

TradingviewScriptsTextResponseParams = TypedDict('TradingviewScriptsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['indicators', 'strategies', 'libraries']],
    'access': NotRequired[Literal['open', 'all']],
    'page': NotRequired[int],
}, total=False)

TradingviewScriptsStreamParams = TypedDict('TradingviewScriptsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tag': NotRequired[str],
    'q': NotRequired[str],
    'editors_picks': NotRequired[bool],
    'sort': NotRequired[Literal['popular', 'recent']],
    'type': NotRequired[Literal['indicators', 'strategies', 'libraries']],
    'access': NotRequired[Literal['open', 'all']],
    'page': NotRequired[int],
}, total=False)

TradingviewScriptDefaultParams = TypedDict('TradingviewScriptDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TradingviewScriptTextResponseParams = TypedDict('TradingviewScriptTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TradingviewScriptStreamParams = TypedDict('TradingviewScriptStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TradingviewSearchDefaultParams = TypedDict('TradingviewSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['stocks', 'funds', 'futures', 'forex', 'cfd', 'crypto', 'index', 'bond', 'economic', 'options']],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'offset': NotRequired[int],
    'exchange': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[Literal['Commercial Services', 'Communications', 'Consumer Durables', 'Consumer Non-Durables', 'Consumer Services', 'Distribution Services', 'Electronic Technology', 'Energy Minerals', 'Finance', 'Government', 'Health Services', 'Health Technology', 'Industrial Services', 'Miscellaneous', 'Non-Energy Minerals', 'Process Industries', 'Producer Manufacturing', 'Retail Trade', 'Technology Services', 'Transportation', 'Utilities']],
    'economic_category': NotRequired[Literal['gdp', 'labor', 'prices', 'health', 'money', 'trade', 'government', 'business', 'consumer', 'housing', 'taxes']],
    'centralization': NotRequired[Literal['cex', 'dex']],
    'has_options': NotRequired[bool],
}, total=False)

TradingviewSearchTextResponseParams = TypedDict('TradingviewSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['stocks', 'funds', 'futures', 'forex', 'cfd', 'crypto', 'index', 'bond', 'economic', 'options']],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'offset': NotRequired[int],
    'exchange': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[Literal['Commercial Services', 'Communications', 'Consumer Durables', 'Consumer Non-Durables', 'Consumer Services', 'Distribution Services', 'Electronic Technology', 'Energy Minerals', 'Finance', 'Government', 'Health Services', 'Health Technology', 'Industrial Services', 'Miscellaneous', 'Non-Energy Minerals', 'Process Industries', 'Producer Manufacturing', 'Retail Trade', 'Technology Services', 'Transportation', 'Utilities']],
    'economic_category': NotRequired[Literal['gdp', 'labor', 'prices', 'health', 'money', 'trade', 'government', 'business', 'consumer', 'housing', 'taxes']],
    'centralization': NotRequired[Literal['cex', 'dex']],
    'has_options': NotRequired[bool],
}, total=False)

TradingviewSearchStreamParams = TypedDict('TradingviewSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['stocks', 'funds', 'futures', 'forex', 'cfd', 'crypto', 'index', 'bond', 'economic', 'options']],
    'lang': NotRequired[Literal['ar', 'de', 'en', 'en_IN', 'es', 'fr', 'he', 'id', 'it', 'ja', 'ko', 'ms', 'pl', 'pt', 'ru', 'th', 'tr', 'vi', 'zh-Hans', 'zh-Hant']],
    'offset': NotRequired[int],
    'exchange': NotRequired[str],
    'country': NotRequired[str],
    'sector': NotRequired[Literal['Commercial Services', 'Communications', 'Consumer Durables', 'Consumer Non-Durables', 'Consumer Services', 'Distribution Services', 'Electronic Technology', 'Energy Minerals', 'Finance', 'Government', 'Health Services', 'Health Technology', 'Industrial Services', 'Miscellaneous', 'Non-Energy Minerals', 'Process Industries', 'Producer Manufacturing', 'Retail Trade', 'Technology Services', 'Transportation', 'Utilities']],
    'economic_category': NotRequired[Literal['gdp', 'labor', 'prices', 'health', 'money', 'trade', 'government', 'business', 'consumer', 'housing', 'taxes']],
    'centralization': NotRequired[Literal['cex', 'dex']],
    'has_options': NotRequired[bool],
}, total=False)

TradingviewSymbolDefaultParams = TypedDict('TradingviewSymbolDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'fields': NotRequired[str],
}, total=False)

TradingviewSymbolTextResponseParams = TypedDict('TradingviewSymbolTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'fields': NotRequired[str],
}, total=False)

TradingviewSymbolStreamParams = TypedDict('TradingviewSymbolStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'fields': NotRequired[str],
}, total=False)

TradingviewSymbolDocumentsDefaultParams = TypedDict('TradingviewSymbolDocumentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolDocumentsTextResponseParams = TypedDict('TradingviewSymbolDocumentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolDocumentsStreamParams = TypedDict('TradingviewSymbolDocumentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolFinancialsDefaultParams = TypedDict('TradingviewSymbolFinancialsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income_statement', 'balance_sheet', 'cash_flow', 'statistics', 'earnings']],
    'period': NotRequired[Literal['annual', 'quarterly']],
}, total=False)

TradingviewSymbolFinancialsTextResponseParams = TypedDict('TradingviewSymbolFinancialsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income_statement', 'balance_sheet', 'cash_flow', 'statistics', 'earnings']],
    'period': NotRequired[Literal['annual', 'quarterly']],
}, total=False)

TradingviewSymbolFinancialsStreamParams = TypedDict('TradingviewSymbolFinancialsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income_statement', 'balance_sheet', 'cash_flow', 'statistics', 'earnings']],
    'period': NotRequired[Literal['annual', 'quarterly']],
}, total=False)

TradingviewSymbolForecastDefaultParams = TypedDict('TradingviewSymbolForecastDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolForecastTextResponseParams = TypedDict('TradingviewSymbolForecastTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolForecastStreamParams = TypedDict('TradingviewSymbolForecastStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

TradingviewSymbolRelatedDefaultParams = TypedDict('TradingviewSymbolRelatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'kind': Required[Literal['bonds', 'etfs', 'contracts']],
}, total=False)

TradingviewSymbolRelatedTextResponseParams = TypedDict('TradingviewSymbolRelatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'kind': Required[Literal['bonds', 'etfs', 'contracts']],
}, total=False)

TradingviewSymbolRelatedStreamParams = TypedDict('TradingviewSymbolRelatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'kind': Required[Literal['bonds', 'etfs', 'contracts']],
}, total=False)

TradingviewSymbolTechnicalsDefaultParams = TypedDict('TradingviewSymbolTechnicalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '5', '15', '30', '60', '120', '240', '1D', '1W', '1M']],
}, total=False)

TradingviewSymbolTechnicalsTextResponseParams = TypedDict('TradingviewSymbolTechnicalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '5', '15', '30', '60', '120', '240', '1D', '1W', '1M']],
}, total=False)

TradingviewSymbolTechnicalsStreamParams = TypedDict('TradingviewSymbolTechnicalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'interval': NotRequired[Literal['1', '5', '15', '30', '60', '120', '240', '1D', '1W', '1M']],
}, total=False)

TradingviewUserDefaultParams = TypedDict('TradingviewUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

TradingviewUserTextResponseParams = TypedDict('TradingviewUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

TradingviewUserStreamParams = TypedDict('TradingviewUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

TradingviewYieldCurveDefaultParams = TypedDict('TradingviewYieldCurveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

TradingviewYieldCurveTextResponseParams = TypedDict('TradingviewYieldCurveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

TradingviewYieldCurveStreamParams = TypedDict('TradingviewYieldCurveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

TradingviewYieldCurveCountriesDefaultParams = TypedDict('TradingviewYieldCurveCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TradingviewYieldCurveCountriesTextResponseParams = TypedDict('TradingviewYieldCurveCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TradingviewYieldCurveCountriesStreamParams = TypedDict('TradingviewYieldCurveCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
