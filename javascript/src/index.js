import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TradingViewClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-tradingview-js/0.1.0" });
    this["brokers"] = (...args) => this.request("tradingview-brokers", ...args);
    this["broker"] = (...args) => this.request("tradingview-broker", ...args);
    this["dividendCalendar"] = (...args) => this.request("tradingview-dividend-calendar", ...args);
    this["earningsCalendar"] = (...args) => this.request("tradingview-earnings-calendar", ...args);
    this["economicCalendar"] = (...args) => this.request("tradingview-economic-calendar", ...args);
    this["economicCalendarCountries"] = (...args) => this.request("tradingview-economic-calendar-countries", ...args);
    this["economicIndicators"] = (...args) => this.request("tradingview-economic-indicators", ...args);
    this["exchanges"] = (...args) => this.request("tradingview-exchanges", ...args);
    this["history"] = (...args) => this.request("tradingview-history", ...args);
    this["ideas"] = (...args) => this.request("tradingview-ideas", ...args);
    this["idea"] = (...args) => this.request("tradingview-idea", ...args);
    this["ideaTags"] = (...args) => this.request("tradingview-idea-tags", ...args);
    this["ipoCalendar"] = (...args) => this.request("tradingview-ipo-calendar", ...args);
    this["marketList"] = (...args) => this.request("tradingview-market-list", ...args);
    this["marketLists"] = (...args) => this.request("tradingview-market-lists", ...args);
    this["minds"] = (...args) => this.request("tradingview-minds", ...args);
    this["news"] = (...args) => this.request("tradingview-news", ...args);
    this["newsFilters"] = (...args) => this.request("tradingview-news-filters", ...args);
    this["newsStory"] = (...args) => this.request("tradingview-news-story", ...args);
    this["optionChain"] = (...args) => this.request("tradingview-option-chain", ...args);
    this["optionExpirations"] = (...args) => this.request("tradingview-option-expirations", ...args);
    this["screener"] = (...args) => this.request("tradingview-screener", ...args);
    this["screenerFields"] = (...args) => this.request("tradingview-screener-fields", ...args);
    this["screenerIndices"] = (...args) => this.request("tradingview-screener-indices", ...args);
    this["screenerMarkets"] = (...args) => this.request("tradingview-screener-markets", ...args);
    this["scripts"] = (...args) => this.request("tradingview-scripts", ...args);
    this["script"] = (...args) => this.request("tradingview-script", ...args);
    this["search"] = (...args) => this.request("tradingview-search", ...args);
    this["symbol"] = (...args) => this.request("tradingview-symbol", ...args);
    this["symbolDocuments"] = (...args) => this.request("tradingview-symbol-documents", ...args);
    this["symbolFinancials"] = (...args) => this.request("tradingview-symbol-financials", ...args);
    this["symbolForecast"] = (...args) => this.request("tradingview-symbol-forecast", ...args);
    this["symbolRelated"] = (...args) => this.request("tradingview-symbol-related", ...args);
    this["symbolTechnicals"] = (...args) => this.request("tradingview-symbol-technicals", ...args);
    this["user"] = (...args) => this.request("tradingview-user", ...args);
    this["yieldCurve"] = (...args) => this.request("tradingview-yield-curve", ...args);
    this["yieldCurveCountries"] = (...args) => this.request("tradingview-yield-curve-countries", ...args);
  }
}

export { TradingViewClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TradingViewClient;
