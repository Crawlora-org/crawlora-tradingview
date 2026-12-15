package net.crawlora.tradingview;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the TradingView endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 37;
    public static final List<String> OPERATION_IDS = List.of(
            "tradingview-broker",
            "tradingview-brokers",
            "tradingview-dividend-calendar",
            "tradingview-earnings-calendar",
            "tradingview-economic-calendar",
            "tradingview-economic-calendar-countries",
            "tradingview-economic-indicators",
            "tradingview-exchanges",
            "tradingview-history",
            "tradingview-idea",
            "tradingview-idea-tags",
            "tradingview-ideas",
            "tradingview-ipo-calendar",
            "tradingview-market-list",
            "tradingview-market-lists",
            "tradingview-minds",
            "tradingview-news",
            "tradingview-news-filters",
            "tradingview-news-story",
            "tradingview-option-chain",
            "tradingview-option-expirations",
            "tradingview-screener",
            "tradingview-screener-fields",
            "tradingview-screener-indices",
            "tradingview-screener-markets",
            "tradingview-script",
            "tradingview-scripts",
            "tradingview-search",
            "tradingview-symbol",
            "tradingview-symbol-documents",
            "tradingview-symbol-financials",
            "tradingview-symbol-forecast",
            "tradingview-symbol-related",
            "tradingview-symbol-technicals",
            "tradingview-user",
            "tradingview-yield-curve",
            "tradingview-yield-curve-countries"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("tradingview-brokers", new Operation("tradingview-brokers", "GET", "/tradingview/brokers", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("stock", "etf", "options", "futures", "forex", "crypto", "cfd", "spread_bets"), "csv")), Map.entry("with_open_account", new Param("with_open_account", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-broker", new Operation("tradingview-broker", "GET", "/tradingview/brokers/detail", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-dividend-calendar", new Operation("tradingview-dividend-calendar", "GET", "/tradingview/dividend-calendar", Map.ofEntries(Map.entry("status", new Param("status", "query", false, "string", List.of("upcoming", "recent"), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-earnings-calendar", new Operation("tradingview-earnings-calendar", "GET", "/tradingview/earnings-calendar", Map.ofEntries(Map.entry("status", new Param("status", "query", false, "string", List.of("upcoming", "reported"), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-economic-calendar", new Operation("tradingview-economic-calendar", "GET", "/tradingview/economic-calendar", Map.ofEntries(Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("countries", new Param("countries", "query", false, "string", List.of(), "csv")), Map.entry("min_importance", new Param("min_importance", "query", false, "integer", List.of("-1", "0", "1"), "csv"))), List.of("application/json")));
        operations.put("tradingview-economic-calendar-countries", new Operation("tradingview-economic-calendar-countries", "GET", "/tradingview/economic-calendar/countries", Map.of(), List.of("application/json")));
        operations.put("tradingview-economic-indicators", new Operation("tradingview-economic-indicators", "GET", "/tradingview/economic-indicators", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-exchanges", new Operation("tradingview-exchanges", "GET", "/tradingview/exchanges", Map.of(), List.of("application/json")));
        operations.put("tradingview-history", new Operation("tradingview-history", "GET", "/tradingview/history", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of("1", "3", "5", "15", "30", "45", "60", "120", "180", "240", "1D", "1W", "1M", "3M", "6M", "12M"), "csv")), Map.entry("bars", new Param("bars", "query", false, "integer", List.of(), "csv")), Map.entry("adjustment", new Param("adjustment", "query", false, "string", List.of("splits", "dividends"), "csv")), Map.entry("session", new Param("session", "query", false, "string", List.of("regular", "extended"), "csv"))), List.of("application/json")));
        operations.put("tradingview-ideas", new Operation("tradingview-ideas", "GET", "/tradingview/ideas", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("tag", new Param("tag", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("editors_picks", new Param("editors_picks", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("popular", "recent"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("trade", "education"), "csv")), Map.entry("video", new Param("video", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-idea", new Operation("tradingview-idea", "GET", "/tradingview/ideas/detail", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-idea-tags", new Operation("tradingview-idea-tags", "GET", "/tradingview/ideas/tags", Map.of(), List.of("application/json")));
        operations.put("tradingview-ipo-calendar", new Operation("tradingview-ipo-calendar", "GET", "/tradingview/ipo-calendar", Map.ofEntries(Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-market-list", new Operation("tradingview-market-list", "GET", "/tradingview/market-list", Map.ofEntries(Map.entry("section", new Param("section", "query", true, "string", List.of(), "csv")), Map.entry("list", new Param("list", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-market-lists", new Operation("tradingview-market-lists", "GET", "/tradingview/market-lists", Map.ofEntries(Map.entry("section", new Param("section", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-minds", new Operation("tradingview-minds", "GET", "/tradingview/minds", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-news", new Operation("tradingview-news", "GET", "/tradingview/news", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of("ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("sector", new Param("sector", "query", false, "string", List.of(), "csv")), Map.entry("corporate_activity", new Param("corporate_activity", "query", false, "string", List.of(), "csv")), Map.entry("economic_category", new Param("economic_category", "query", false, "string", List.of(), "csv")), Map.entry("crypto_topic", new Param("crypto_topic", "query", false, "string", List.of(), "csv")), Map.entry("provider", new Param("provider", "query", false, "string", List.of(), "csv")), Map.entry("priority", new Param("priority", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-news-filters", new Operation("tradingview-news-filters", "GET", "/tradingview/news/filters", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of("ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("tradingview-news-story", new Operation("tradingview-news-story", "GET", "/tradingview/news/story", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"), "csv"))), List.of("application/json")));
        operations.put("tradingview-option-chain", new Operation("tradingview-option-chain", "GET", "/tradingview/options/chain", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("expiration", new Param("expiration", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("call", "put"), "csv")), Map.entry("root", new Param("root", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-option-expirations", new Operation("tradingview-option-expirations", "GET", "/tradingview/options/expirations", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-screener", new Operation("tradingview-screener", "GET", "/tradingview/screener", Map.ofEntries(Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv")), Map.entry("columns", new Param("columns", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi")), Map.entry("index", new Param("index", "query", false, "string", List.of(), "csv")), Map.entry("tickers", new Param("tickers", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of(), "csv")), Map.entry("sort_order", new Param("sort_order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-screener-fields", new Operation("tradingview-screener-fields", "GET", "/tradingview/screener/fields", Map.ofEntries(Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv"))), List.of("application/json")));
        operations.put("tradingview-screener-indices", new Operation("tradingview-screener-indices", "GET", "/tradingview/screener/indices", Map.ofEntries(Map.entry("market", new Param("market", "query", false, "string", List.of("america", "argentina", "australia", "austria", "bahrain", "bangladesh", "belgium", "bulgaria", "brazil", "canada", "chile", "china", "colombia", "croatia", "cyprus", "czech", "denmark", "egypt", "estonia", "finland", "france", "germany", "greece", "hongkong", "hungary", "iceland", "india", "indonesia", "ireland", "israel", "italy", "japan", "kenya", "kuwait", "latvia", "lithuania", "luxembourg", "malaysia", "mexico", "morocco", "netherlands", "newzealand", "nigeria", "norway", "oman", "pakistan", "peru", "philippines", "poland", "portugal", "qatar", "romania", "russia", "ksa", "serbia", "singapore", "slovakia", "slovenia", "rsa", "korea", "spain", "srilanka", "sweden", "switzerland", "taiwan", "thailand", "tunisia", "turkey", "uae", "uk", "venezuela", "vietnam", "forex", "crypto", "coin", "cfd", "bonds", "bond", "futures", "global"), "csv"))), List.of("application/json")));
        operations.put("tradingview-screener-markets", new Operation("tradingview-screener-markets", "GET", "/tradingview/screener/markets", Map.of(), List.of("application/json")));
        operations.put("tradingview-scripts", new Operation("tradingview-scripts", "GET", "/tradingview/scripts", Map.ofEntries(Map.entry("tag", new Param("tag", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("editors_picks", new Param("editors_picks", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("popular", "recent"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("indicators", "strategies", "libraries"), "csv")), Map.entry("access", new Param("access", "query", false, "string", List.of("open", "all"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-script", new Operation("tradingview-script", "GET", "/tradingview/scripts/detail", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-search", new Operation("tradingview-search", "GET", "/tradingview/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("stocks", "funds", "futures", "forex", "cfd", "crypto", "index", "bond", "economic", "options"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("ar", "de", "en", "en_IN", "es", "fr", "he", "id", "it", "ja", "ko", "ms", "pl", "pt", "ru", "th", "tr", "vi", "zh-Hans", "zh-Hant"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("exchange", new Param("exchange", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("sector", new Param("sector", "query", false, "string", List.of("Commercial Services", "Communications", "Consumer Durables", "Consumer Non-Durables", "Consumer Services", "Distribution Services", "Electronic Technology", "Energy Minerals", "Finance", "Government", "Health Services", "Health Technology", "Industrial Services", "Miscellaneous", "Non-Energy Minerals", "Process Industries", "Producer Manufacturing", "Retail Trade", "Technology Services", "Transportation", "Utilities"), "csv")), Map.entry("economic_category", new Param("economic_category", "query", false, "string", List.of("gdp", "labor", "prices", "health", "money", "trade", "government", "business", "consumer", "housing", "taxes"), "csv")), Map.entry("centralization", new Param("centralization", "query", false, "string", List.of("cex", "dex"), "csv")), Map.entry("has_options", new Param("has_options", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol", new Operation("tradingview-symbol", "GET", "/tradingview/symbol", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("fields", new Param("fields", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol-documents", new Operation("tradingview-symbol-documents", "GET", "/tradingview/symbol/documents", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol-financials", new Operation("tradingview-symbol-financials", "GET", "/tradingview/symbol/financials", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("statement", new Param("statement", "query", false, "string", List.of("income_statement", "balance_sheet", "cash_flow", "statistics", "earnings"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("annual", "quarterly"), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol-forecast", new Operation("tradingview-symbol-forecast", "GET", "/tradingview/symbol/forecast", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol-related", new Operation("tradingview-symbol-related", "GET", "/tradingview/symbol/related", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("kind", new Param("kind", "query", true, "string", List.of("bonds", "etfs", "contracts"), "csv"))), List.of("application/json")));
        operations.put("tradingview-symbol-technicals", new Operation("tradingview-symbol-technicals", "GET", "/tradingview/symbol/technicals", Map.ofEntries(Map.entry("symbol", new Param("symbol", "query", true, "string", List.of(), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of("1", "5", "15", "30", "60", "120", "240", "1D", "1W", "1M"), "csv"))), List.of("application/json")));
        operations.put("tradingview-user", new Operation("tradingview-user", "GET", "/tradingview/user", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-yield-curve", new Operation("tradingview-yield-curve", "GET", "/tradingview/yield-curve", Map.ofEntries(Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("tradingview-yield-curve-countries", new Operation("tradingview-yield-curve-countries", "GET", "/tradingview/yield-curve/countries", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown TradingView operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object brokers(Map<String, ?> params) { return request("tradingview-brokers", params); }
    public Object broker(Map<String, ?> params) { return request("tradingview-broker", params); }
    public Object dividendCalendar(Map<String, ?> params) { return request("tradingview-dividend-calendar", params); }
    public Object earningsCalendar(Map<String, ?> params) { return request("tradingview-earnings-calendar", params); }
    public Object economicCalendar(Map<String, ?> params) { return request("tradingview-economic-calendar", params); }
    public Object economicCalendarCountries(Map<String, ?> params) { return request("tradingview-economic-calendar-countries", params); }
    public Object economicIndicators(Map<String, ?> params) { return request("tradingview-economic-indicators", params); }
    public Object exchanges(Map<String, ?> params) { return request("tradingview-exchanges", params); }
    public Object history(Map<String, ?> params) { return request("tradingview-history", params); }
    public Object ideas(Map<String, ?> params) { return request("tradingview-ideas", params); }
    public Object idea(Map<String, ?> params) { return request("tradingview-idea", params); }
    public Object ideaTags(Map<String, ?> params) { return request("tradingview-idea-tags", params); }
    public Object ipoCalendar(Map<String, ?> params) { return request("tradingview-ipo-calendar", params); }
    public Object marketList(Map<String, ?> params) { return request("tradingview-market-list", params); }
    public Object marketLists(Map<String, ?> params) { return request("tradingview-market-lists", params); }
    public Object minds(Map<String, ?> params) { return request("tradingview-minds", params); }
    public Object news(Map<String, ?> params) { return request("tradingview-news", params); }
    public Object newsFilters(Map<String, ?> params) { return request("tradingview-news-filters", params); }
    public Object newsStory(Map<String, ?> params) { return request("tradingview-news-story", params); }
    public Object optionChain(Map<String, ?> params) { return request("tradingview-option-chain", params); }
    public Object optionExpirations(Map<String, ?> params) { return request("tradingview-option-expirations", params); }
    public Object screener(Map<String, ?> params) { return request("tradingview-screener", params); }
    public Object screenerFields(Map<String, ?> params) { return request("tradingview-screener-fields", params); }
    public Object screenerIndices(Map<String, ?> params) { return request("tradingview-screener-indices", params); }
    public Object screenerMarkets(Map<String, ?> params) { return request("tradingview-screener-markets", params); }
    public Object scripts(Map<String, ?> params) { return request("tradingview-scripts", params); }
    public Object script(Map<String, ?> params) { return request("tradingview-script", params); }
    public Object search(Map<String, ?> params) { return request("tradingview-search", params); }
    public Object symbol(Map<String, ?> params) { return request("tradingview-symbol", params); }
    public Object symbolDocuments(Map<String, ?> params) { return request("tradingview-symbol-documents", params); }
    public Object symbolFinancials(Map<String, ?> params) { return request("tradingview-symbol-financials", params); }
    public Object symbolForecast(Map<String, ?> params) { return request("tradingview-symbol-forecast", params); }
    public Object symbolRelated(Map<String, ?> params) { return request("tradingview-symbol-related", params); }
    public Object symbolTechnicals(Map<String, ?> params) { return request("tradingview-symbol-technicals", params); }
    public Object user(Map<String, ?> params) { return request("tradingview-user", params); }
    public Object yieldCurve(Map<String, ?> params) { return request("tradingview-yield-curve", params); }
    public Object yieldCurveCountries(Map<String, ?> params) { return request("tradingview-yield-curve-countries", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
