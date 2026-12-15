<?php

declare(strict_types=1);

namespace Crawlora\Tradingview;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'tradingview';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 37;
    public const OPERATION_IDS = ["tradingview-broker", "tradingview-brokers", "tradingview-dividend-calendar", "tradingview-earnings-calendar", "tradingview-economic-calendar", "tradingview-economic-calendar-countries", "tradingview-economic-indicators", "tradingview-exchanges", "tradingview-history", "tradingview-idea", "tradingview-idea-tags", "tradingview-ideas", "tradingview-ipo-calendar", "tradingview-market-list", "tradingview-market-lists", "tradingview-minds", "tradingview-news", "tradingview-news-filters", "tradingview-news-story", "tradingview-option-chain", "tradingview-option-expirations", "tradingview-screener", "tradingview-screener-fields", "tradingview-screener-indices", "tradingview-screener-markets", "tradingview-script", "tradingview-scripts", "tradingview-search", "tradingview-symbol", "tradingview-symbol-documents", "tradingview-symbol-financials", "tradingview-symbol-forecast", "tradingview-symbol-related", "tradingview-symbol-technicals", "tradingview-user", "tradingview-yield-curve", "tradingview-yield-curve-countries"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"tradingview-broker": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-broker", "method": "GET", "params": [{"description": "slug_name of a broker from the brokers endpoint, such as OANDA.", "in": "query", "name": "slug", "required": true, "type": "string"}, {"default": "US", "description": "Two-letter country code of the visitor the directory is shown to.", "in": "query", "name": "country", "type": "string"}], "path": "/tradingview/brokers/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-brokers": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-brokers", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code of the visitor the directory is shown to.", "in": "query", "name": "country", "type": "string"}, {"description": "Instrument the broker trades.", "enum": ["stock", "etf", "options", "futures", "forex", "crypto", "cfd", "spread_bets"], "in": "query", "name": "type", "type": "string"}, {"default": false, "description": "Only brokers that offer account opening through TradingView.", "in": "query", "name": "with_open_account", "type": "boolean"}], "path": "/tradingview/brokers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"enum": ["stock", "etf", "options", "futures", "forex", "crypto", "cfd", "spread_bets"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "with_open_account", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "tradingview-dividend-calendar": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-dividend-calendar", "method": "GET", "params": [{"default": "upcoming", "description": "upcoming for events to come, recent for events already past. Default upcoming.", "enum": ["upcoming", "recent"], "in": "query", "name": "status", "type": "string"}, {"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"description": "First day of the window, YYYY-MM-DD (UTC).", "in": "query", "name": "from", "type": "string"}, {"description": "Last day of the window, YYYY-MM-DD (UTC). The window may span at most 120 days.", "in": "query", "name": "to", "type": "string"}, {"default": 50, "description": "Rows per page.", "in": "query", "maximum": 200, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Rows to skip.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/tradingview/dividend-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["upcoming", "recent"], "in": "query", "name": "status", "type": "string"}, {"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-earnings-calendar": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-earnings-calendar", "method": "GET", "params": [{"default": "upcoming", "description": "upcoming for events to come, reported for events already past. Default upcoming.", "enum": ["upcoming", "reported"], "in": "query", "name": "status", "type": "string"}, {"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"description": "First day of the window, YYYY-MM-DD (UTC).", "in": "query", "name": "from", "type": "string"}, {"description": "Last day of the window, YYYY-MM-DD (UTC). The window may span at most 120 days.", "in": "query", "name": "to", "type": "string"}, {"default": 50, "description": "Rows per page.", "in": "query", "maximum": 200, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Rows to skip.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/tradingview/earnings-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["upcoming", "reported"], "in": "query", "name": "status", "type": "string"}, {"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-economic-calendar": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-economic-calendar", "method": "GET", "params": [{"description": "Start of the window, YYYY-MM-DD or RFC 3339. Requires to.", "in": "query", "name": "from", "type": "string"}, {"description": "End of the window, YYYY-MM-DD (end of that day, UTC) or RFC 3339. Requires from.", "in": "query", "name": "to", "type": "string"}, {"description": "Comma-separated country codes. Omit for the upstream default set. Accepted: AE, AO, AR, AT, AU, BD, BE, BG, BH, BR, BW, CA, CH, CL, CN, CO, CY, CZ, DE, DK, EE, EG, ES, ET, EU, FI, FR, GB, GH, GR, HK, HR, HU, ID, IL, IN, IS, IT, JP, KE, KR, KW, LK, LT, LV, MA, MU, MW, MX, MY, MZ, NA, NG, NL, NO, NZ, OM, PE, PH, PK, PL, PT, QA, RO, RS, RU, RW, SA, SC, SE, SG, SI, SK, TH, TN, TR, TW, TZ, UA, UG, US, VE, VN, ZA, ZM, ZW.", "in": "query", "name": "countries", "type": "string"}, {"description": "Lowest importance to include: -1 (low), 0 (medium) or 1 (high).", "enum": [-1, 0, 1], "in": "query", "name": "min_importance", "type": "integer"}], "path": "/tradingview/economic-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "countries", "type": "string"}, {"enum": ["-1", "0", "1"], "in": "query", "name": "min_importance", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-economic-calendar-countries": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-economic-calendar-countries", "method": "GET", "params": [], "path": "/tradingview/economic-calendar/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tradingview-economic-indicators": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-economic-indicators", "method": "GET", "params": [{"description": "Two-letter code of one economy on the heatmap, such as US or JP.", "in": "query", "name": "country", "type": "string"}], "path": "/tradingview/economic-indicators", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-exchanges": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-exchanges", "method": "GET", "params": [], "path": "/tradingview/exchanges", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tradingview-history": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-history", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"default": "1D", "description": "Candle length: minutes as a number, then 1D, 1W, 1M, 3M, 6M and 12M. Default 1D.", "enum": ["1", "3", "5", "15", "30", "45", "60", "120", "180", "240", "1D", "1W", "1M", "3M", "6M", "12M"], "in": "query", "name": "interval", "type": "string"}, {"default": 300, "description": "Number of most recent candles.", "in": "query", "maximum": 5000, "minimum": 1, "name": "bars", "type": "integer"}, {"default": "splits", "description": "Price adjustment: splits only, or splits and dividends. Default splits.", "enum": ["splits", "dividends"], "in": "query", "name": "adjustment", "type": "string"}, {"default": "regular", "description": "Trading hours to include. Default regular.", "enum": ["regular", "extended"], "in": "query", "name": "session", "type": "string"}], "path": "/tradingview/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"enum": ["1", "3", "5", "15", "30", "45", "60", "120", "180", "240", "1D", "1W", "1M", "3M", "6M", "12M"], "in": "query", "name": "interval", "type": "string"}, {"in": "query", "name": "bars", "type": "integer"}, {"enum": ["splits", "dividends"], "in": "query", "name": "adjustment", "type": "string"}, {"enum": ["regular", "extended"], "in": "query", "name": "session", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-idea": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-idea", "method": "GET", "params": [{"description": "The 8-character publication id, which is the image_url of a listing item.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/tradingview/ideas/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-idea-tags": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-idea-tags", "method": "GET", "params": [], "path": "/tradingview/ideas/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tradingview-ideas": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-ideas", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Topic tag such as bitcoin or trend-analysis. The idea tags endpoint lists the published ones.", "in": "query", "name": "tag", "type": "string"}, {"description": "Words to search for. At most 100 characters.", "in": "query", "name": "q", "type": "string"}, {"default": false, "description": "Only the editors' picks.", "in": "query", "name": "editors_picks", "type": "boolean"}, {"default": "popular", "description": "Order of the listing. Default popular.", "enum": ["popular", "recent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Trade ideas or educational posts. Omit for both.", "enum": ["trade", "education"], "in": "query", "name": "type", "type": "string"}, {"default": false, "description": "Only video ideas.", "in": "query", "name": "video", "type": "boolean"}, {"default": 1, "description": "Page number. A page past the end returns no items.", "in": "query", "maximum": 500, "minimum": 1, "name": "page", "type": "integer"}], "path": "/tradingview/ideas", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "editors_picks", "type": "boolean"}, {"enum": ["popular", "recent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["trade", "education"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "video", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-ipo-calendar": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-ipo-calendar", "method": "GET", "params": [{"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"description": "First day of the window, YYYY-MM-DD (UTC).", "in": "query", "name": "from", "type": "string"}, {"description": "Last day of the window, YYYY-MM-DD (UTC). The window may span at most 120 days.", "in": "query", "name": "to", "type": "string"}, {"default": 50, "description": "Rows per page.", "in": "query", "maximum": 200, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Rows to skip.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/tradingview/ipo-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-market-list": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-market-list", "method": "GET", "params": [{"description": "Section from the market lists endpoint, such as stocks-usa.", "in": "query", "name": "section", "required": true, "type": "string"}, {"description": "List from the market lists endpoint, such as market-movers-gainers.", "in": "query", "name": "list", "required": true, "type": "string"}], "path": "/tradingview/market-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section", "required": true, "type": "string"}, {"in": "query", "name": "list", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-market-lists": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-market-lists", "method": "GET", "params": [{"description": "Only this section, such as stocks-usa or etfs.", "in": "query", "name": "section", "type": "string"}], "path": "/tradingview/market-lists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-minds": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-minds", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"default": 20, "description": "Posts per page.", "in": "query", "maximum": 50, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "next_cursor of an earlier page.", "in": "query", "name": "cursor", "type": "string"}], "path": "/tradingview/minds", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-news": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-news", "method": "GET", "params": [{"default": "en", "description": "Language of the returned text. Default en.", "enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}, {"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated asset classes: stock, etf, crypto, forex, index, futures, bond, corp_bond, economic.", "in": "query", "name": "market", "type": "string"}, {"description": "Comma-separated two-letter market country codes, such as US,JP, at most 20. The news filters endpoint lists them.", "in": "query", "name": "country", "type": "string"}, {"description": "Comma-separated sectors: Commercial Services, Communications, Consumer Durables, Consumer Non-Durables, Consumer Services, Distribution Services, Electronic Technology, Energy Minerals, Finance, Government, Health Services, Health Technology, Industrial Services, Miscellaneous, Non-Energy Minerals, Process Industries, Producer Manufacturing, Retail Trade, Technology Services, Transportation, Utilities.", "in": "query", "name": "sector", "type": "string"}, {"description": "Comma-separated corporate activities: ipo, earnings, earnings_calls, dividends, share_buybacks, strategy_business_products, mergers_and_acquisitions, management, insider_trading, ownership_changes, esg, recommendation, credit_ratings.", "in": "query", "name": "corporate_activity", "type": "string"}, {"description": "Comma-separated economic categories: gdp, labor, prices, health, money, trade, government, business, consumer, housing, taxes.", "in": "query", "name": "economic_category", "type": "string"}, {"description": "Comma-separated crypto topics: market, etfs, pegs_reserves_and_liquidity, regulation, adoption, technology, security, fundraising, tokenomics, exchanges, people.", "in": "query", "name": "crypto_topic", "type": "string"}, {"description": "Comma-separated news provider ids, such as reuters or dow-jones, at most 20. The news filters endpoint lists them.", "in": "query", "name": "provider", "type": "string"}, {"description": "Comma-separated priorities: flash, important, top_stories, key_facts.", "in": "query", "name": "priority", "type": "string"}], "path": "/tradingview/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "sector", "type": "string"}, {"in": "query", "name": "corporate_activity", "type": "string"}, {"in": "query", "name": "economic_category", "type": "string"}, {"in": "query", "name": "crypto_topic", "type": "string"}, {"in": "query", "name": "provider", "type": "string"}, {"in": "query", "name": "priority", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-news-filters": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-news-filters", "method": "GET", "params": [{"default": "en", "description": "Language of the returned text. Default en.", "enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}], "path": "/tradingview/news/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-news-story": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-news-story", "method": "GET", "params": [{"description": "Story id from the news endpoint.", "in": "query", "name": "id", "required": true, "type": "string"}, {"default": "en", "description": "Language of the returned text. Default en.", "enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}], "path": "/tradingview/news/story", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-option-chain": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-option-chain", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"description": "Expiry date, YYYY-MM-DD, from the option expirations endpoint.", "in": "query", "name": "expiration", "required": true, "type": "string"}, {"description": "Only calls or only puts. Omit for both.", "enum": ["call", "put"], "in": "query", "name": "type", "type": "string"}, {"description": "Option root, for underlyings with more than one, such as SPXW.", "in": "query", "name": "root", "type": "string"}], "path": "/tradingview/options/chain", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"in": "query", "name": "expiration", "required": true, "type": "string"}, {"enum": ["call", "put"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "root", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-option-expirations": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-option-expirations", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}], "path": "/tradingview/options/expirations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-screener": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-screener", "method": "GET", "params": [{"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"description": "Comma-separated fields to return, at most 60. Default: name, description, type, exchange, currency, close, change, change_abs, volume, market_cap_basic.", "in": "query", "name": "columns", "type": "string"}, {"collectionFormat": "multi", "description": "Repeatable field:operation:value condition, at most 20, such as close:greater:10 or exchange:in_range:NYSE,NASDAQ. empty and nempty take no value. Operations: less, greater, equal, nequal, eless, egreater, in_range, not_in_range, empty, nempty, crosses, crosses_above, crosses_below, match, nmatch, smatch, has, has_none_of, above%, below%, in_range%, in_day_range, in_week_range, in_month_range, in_year_range.", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}, {"description": "Keep only the members of an index, such as SP:SPX. The screener indices endpoint lists them. Not with tickers.", "in": "query", "name": "index", "type": "string"}, {"description": "Comma-separated EXCHANGE:SYMBOL tickers to return, at most 100. Not with index.", "in": "query", "name": "tickers", "type": "string"}, {"description": "Field to sort by. Omit for the upstream default order.", "in": "query", "name": "sort_by", "type": "string"}, {"default": "desc", "description": "Sort direction, used with sort_by. Default desc.", "enum": ["asc", "desc"], "in": "query", "name": "sort_order", "type": "string"}, {"default": 50, "description": "Rows per page.", "in": "query", "maximum": 200, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 0, "description": "Rows to skip.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}], "path": "/tradingview/screener", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "columns", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"in": "query", "name": "index", "type": "string"}, {"in": "query", "name": "tickers", "type": "string"}, {"in": "query", "name": "sort_by", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort_order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-screener-fields": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-screener-fields", "method": "GET", "params": [{"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}], "path": "/tradingview/screener/fields", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-screener-indices": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-screener-indices", "method": "GET", "params": [{"default": "america", "description": "Screener market. Default america. List them with /tradingview/screener/markets.", "enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}], "path": "/tradingview/screener/indices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"], "in": "query", "name": "market", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-screener-markets": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-screener-markets", "method": "GET", "params": [], "path": "/tradingview/screener/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "tradingview-script": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-script", "method": "GET", "params": [{"description": "The 8-character publication id, which is the image_url of a listing item.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/tradingview/scripts/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-scripts": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-scripts", "method": "GET", "params": [{"description": "Topic tag such as bitcoin or trend-analysis. The idea tags endpoint lists the published ones.", "in": "query", "name": "tag", "type": "string"}, {"description": "Words to search for. At most 100 characters.", "in": "query", "name": "q", "type": "string"}, {"default": false, "description": "Only the editors' picks.", "in": "query", "name": "editors_picks", "type": "boolean"}, {"default": "popular", "description": "Order of the listing. Default popular.", "enum": ["popular", "recent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Script kind. Omit for every kind.", "enum": ["indicators", "strategies", "libraries"], "in": "query", "name": "type", "type": "string"}, {"default": "open", "description": "open for open-source scripts only, all to include protected and invite-only ones. Default open.", "enum": ["open", "all"], "in": "query", "name": "access", "type": "string"}, {"default": 1, "description": "Page number. A page past the end returns no items.", "in": "query", "maximum": 500, "minimum": 1, "name": "page", "type": "integer"}], "path": "/tradingview/scripts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "editors_picks", "type": "boolean"}, {"enum": ["popular", "recent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["indicators", "strategies", "libraries"], "in": "query", "name": "type", "type": "string"}, {"enum": ["open", "all"], "in": "query", "name": "access", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "tradingview-search": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-search", "method": "GET", "params": [{"description": "Ticker, company or fund name, ISIN or CUSIP, such as apple or US0378331005. At most 100 characters. Required unless type is economic.", "in": "query", "name": "q", "type": "string"}, {"description": "Instrument class to search. Omit to search every class.", "enum": ["stocks", "funds", "futures", "forex", "cfd", "crypto", "index", "bond", "economic", "options"], "in": "query", "name": "type", "type": "string"}, {"default": "en", "description": "Language of the returned text. Default en.", "enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}, {"default": 0, "description": "Number of results to skip.", "in": "query", "maximum": 10000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Exchange code to search within, such as NASDAQ or LSE, as returned in a result's source_id or prefix.", "in": "query", "name": "exchange", "type": "string"}, {"description": "Two-letter country code such as JP. Applies with type stocks, funds, bond, economic or index.", "in": "query", "name": "country", "type": "string"}, {"description": "Sector to keep. Applies with type stocks.", "enum": ["Commercial Services", "Communications", "Consumer Durables", "Consumer Non-Durables", "Consumer Services", "Distribution Services", "Electronic Technology", "Energy Minerals", "Finance", "Government", "Health Services", "Health Technology", "Industrial Services", "Miscellaneous", "Non-Energy Minerals", "Process Industries", "Producer Manufacturing", "Retail Trade", "Technology Services", "Transportation", "Utilities"], "in": "query", "name": "sector", "type": "string"}, {"description": "Indicator category. Applies with type economic.", "enum": ["gdp", "labor", "prices", "health", "money", "trade", "government", "business", "consumer", "housing", "taxes"], "in": "query", "name": "economic_category", "type": "string"}, {"description": "Centralized or decentralized venues. Applies with type crypto.", "enum": ["cex", "dex"], "in": "query", "name": "centralization", "type": "string"}, {"default": false, "description": "Keep only instruments with listed options. Applies with type stocks.", "in": "query", "name": "has_options", "type": "boolean"}], "path": "/tradingview/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["stocks", "funds", "futures", "forex", "cfd", "crypto", "index", "bond", "economic", "options"], "in": "query", "name": "type", "type": "string"}, {"enum": ["ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"], "in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "exchange", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"enum": ["Commercial Services", "Communications", "Consumer Durables", "Consumer Non-Durables", "Consumer Services", "Distribution Services", "Electronic Technology", "Energy Minerals", "Finance", "Government", "Health Services", "Health Technology", "Industrial Services", "Miscellaneous", "Non-Energy Minerals", "Process Industries", "Producer Manufacturing", "Retail Trade", "Technology Services", "Transportation", "Utilities"], "in": "query", "name": "sector", "type": "string"}, {"enum": ["gdp", "labor", "prices", "health", "money", "trade", "government", "business", "consumer", "housing", "taxes"], "in": "query", "name": "economic_category", "type": "string"}, {"enum": ["cex", "dex"], "in": "query", "name": "centralization", "type": "string"}, {"in": "query", "name": "has_options", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"description": "Comma-separated field names, at most 60. Default: name, description, type, subtype, typespecs, exchange, country, sector, industry, currency, fundamental_currency_code, isin, cusip, logoid, update_mode, close, open, high, low, change, change_abs, volume, average_volume_10d_calc, relative_volume_10d_calc, market_cap_basic, price_earnings_ttm, earnings_per_share_diluted_ttm, dividends_yield_current, beta_1_year, price_52_week_high, price_52_week_low, Perf.W, Perf.1M, Perf.3M, Perf.6M, Perf.YTD, Perf.Y, total_revenue_ttm, net_income_ttm, number_of_employees, total_shares_outstanding_fundamental, float_shares_outstanding, earnings_release_date, earnings_release_next_date, Recommend.All, Recommend.MA, Recommend.Other, RSI.", "in": "query", "name": "fields", "type": "string"}], "path": "/tradingview/symbol", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"in": "query", "name": "fields", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol-documents": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol-documents", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}], "path": "/tradingview/symbol/documents", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol-financials": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol-financials", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"default": "income_statement", "description": "Which statement to return. Default income_statement.", "enum": ["income_statement", "balance_sheet", "cash_flow", "statistics", "earnings"], "in": "query", "name": "statement", "type": "string"}, {"default": "annual", "description": "Fiscal period length. Default annual.", "enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}], "path": "/tradingview/symbol/financials", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"enum": ["income_statement", "balance_sheet", "cash_flow", "statistics", "earnings"], "in": "query", "name": "statement", "type": "string"}, {"enum": ["annual", "quarterly"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol-forecast": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol-forecast", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}], "path": "/tradingview/symbol/forecast", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol-related": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol-related", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"description": "bonds issued by the company, etfs holding the share, or futures contracts.", "enum": ["bonds", "etfs", "contracts"], "in": "query", "name": "kind", "required": true, "type": "string"}], "path": "/tradingview/symbol/related", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"enum": ["bonds", "etfs", "contracts"], "in": "query", "name": "kind", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-symbol-technicals": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-symbol-technicals", "method": "GET", "params": [{"description": "Ticker as EXCHANGE:SYMBOL, such as NASDAQ:AAPL, from the search endpoint's ticker.", "in": "query", "name": "symbol", "required": true, "type": "string"}, {"default": "1D", "description": "Timeframe. Default 1D.", "enum": ["1", "5", "15", "30", "60", "120", "240", "1D", "1W", "1M"], "in": "query", "name": "interval", "type": "string"}], "path": "/tradingview/symbol/technicals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "symbol", "required": true, "type": "string"}, {"enum": ["1", "5", "15", "30", "60", "120", "240", "1D", "1W", "1M"], "in": "query", "name": "interval", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-user": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-user", "method": "GET", "params": [{"description": "TradingView user name, as in a listing item's user.", "in": "query", "name": "username", "required": true, "type": "string"}], "path": "/tradingview/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-yield-curve": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-yield-curve", "method": "GET", "params": [{"default": "america", "description": "Country id from the yield curve countries endpoint, such as america or japan.", "in": "query", "name": "country", "type": "string"}], "path": "/tradingview/yield-curve", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "tradingview-yield-curve-countries": {"bodyParam": null, "bodyRequired": false, "id": "tradingview-yield-curve-countries", "method": "GET", "params": [], "path": "/tradingview/yield-curve/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-tradingview-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brokers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-brokers", $params, $responseType);
    }
    public function broker(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-broker", $params, $responseType);
    }
    public function dividend_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-dividend-calendar", $params, $responseType);
    }
    public function earnings_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-earnings-calendar", $params, $responseType);
    }
    public function economic_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-economic-calendar", $params, $responseType);
    }
    public function economic_calendar_countries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-economic-calendar-countries", $params, $responseType);
    }
    public function economic_indicators(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-economic-indicators", $params, $responseType);
    }
    public function exchanges(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-exchanges", $params, $responseType);
    }
    public function history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-history", $params, $responseType);
    }
    public function ideas(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-ideas", $params, $responseType);
    }
    public function idea(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-idea", $params, $responseType);
    }
    public function idea_tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-idea-tags", $params, $responseType);
    }
    public function ipo_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-ipo-calendar", $params, $responseType);
    }
    public function market_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-market-list", $params, $responseType);
    }
    public function market_lists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-market-lists", $params, $responseType);
    }
    public function minds(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-minds", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-news", $params, $responseType);
    }
    public function news_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-news-filters", $params, $responseType);
    }
    public function news_story(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-news-story", $params, $responseType);
    }
    public function option_chain(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-option-chain", $params, $responseType);
    }
    public function option_expirations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-option-expirations", $params, $responseType);
    }
    public function screener(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-screener", $params, $responseType);
    }
    public function screener_fields(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-screener-fields", $params, $responseType);
    }
    public function screener_indices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-screener-indices", $params, $responseType);
    }
    public function screener_markets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-screener-markets", $params, $responseType);
    }
    public function scripts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-scripts", $params, $responseType);
    }
    public function script(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-script", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-search", $params, $responseType);
    }
    public function symbol(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol", $params, $responseType);
    }
    public function symbol_documents(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol-documents", $params, $responseType);
    }
    public function symbol_financials(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol-financials", $params, $responseType);
    }
    public function symbol_forecast(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol-forecast", $params, $responseType);
    }
    public function symbol_related(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol-related", $params, $responseType);
    }
    public function symbol_technicals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-symbol-technicals", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-user", $params, $responseType);
    }
    public function yield_curve(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-yield-curve", $params, $responseType);
    }
    public function yield_curve_countries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("tradingview-yield-curve-countries", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
