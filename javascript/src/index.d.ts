import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class TradingViewClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brokers(params?: OperationParamsMap["tradingview-brokers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broker(params: OperationParamsMap["tradingview-broker"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dividendCalendar(params?: OperationParamsMap["tradingview-dividend-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  earningsCalendar(params?: OperationParamsMap["tradingview-earnings-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  economicCalendar(params?: OperationParamsMap["tradingview-economic-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  economicCalendarCountries(params?: OperationParamsMap["tradingview-economic-calendar-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  economicIndicators(params?: OperationParamsMap["tradingview-economic-indicators"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchanges(params?: OperationParamsMap["tradingview-exchanges"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  history(params: OperationParamsMap["tradingview-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ideas(params?: OperationParamsMap["tradingview-ideas"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  idea(params: OperationParamsMap["tradingview-idea"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ideaTags(params?: OperationParamsMap["tradingview-idea-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ipoCalendar(params?: OperationParamsMap["tradingview-ipo-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketList(params: OperationParamsMap["tradingview-market-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketLists(params?: OperationParamsMap["tradingview-market-lists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  minds(params: OperationParamsMap["tradingview-minds"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["tradingview-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsFilters(params?: OperationParamsMap["tradingview-news-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsStory(params: OperationParamsMap["tradingview-news-story"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  optionChain(params: OperationParamsMap["tradingview-option-chain"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  optionExpirations(params: OperationParamsMap["tradingview-option-expirations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screener(params?: OperationParamsMap["tradingview-screener"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screenerFields(params?: OperationParamsMap["tradingview-screener-fields"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screenerIndices(params?: OperationParamsMap["tradingview-screener-indices"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screenerMarkets(params?: OperationParamsMap["tradingview-screener-markets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scripts(params?: OperationParamsMap["tradingview-scripts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  script(params: OperationParamsMap["tradingview-script"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["tradingview-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbol(params: OperationParamsMap["tradingview-symbol"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbolDocuments(params: OperationParamsMap["tradingview-symbol-documents"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbolFinancials(params: OperationParamsMap["tradingview-symbol-financials"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbolForecast(params: OperationParamsMap["tradingview-symbol-forecast"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbolRelated(params: OperationParamsMap["tradingview-symbol-related"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbolTechnicals(params: OperationParamsMap["tradingview-symbol-technicals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["tradingview-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  yieldCurve(params?: OperationParamsMap["tradingview-yield-curve"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  yieldCurveCountries(params?: OperationParamsMap["tradingview-yield-curve-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brokers(params?: OperationParamsMap["tradingview-brokers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broker(params: OperationParamsMap["tradingview-broker"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dividendCalendar(params?: OperationParamsMap["tradingview-dividend-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  earningsCalendar(params?: OperationParamsMap["tradingview-earnings-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  economicCalendar(params?: OperationParamsMap["tradingview-economic-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  economicCalendarCountries(params?: OperationParamsMap["tradingview-economic-calendar-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  economicIndicators(params?: OperationParamsMap["tradingview-economic-indicators"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchanges(params?: OperationParamsMap["tradingview-exchanges"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  history(params: OperationParamsMap["tradingview-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ideas(params?: OperationParamsMap["tradingview-ideas"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  idea(params: OperationParamsMap["tradingview-idea"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ideaTags(params?: OperationParamsMap["tradingview-idea-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ipoCalendar(params?: OperationParamsMap["tradingview-ipo-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketList(params: OperationParamsMap["tradingview-market-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketLists(params?: OperationParamsMap["tradingview-market-lists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  minds(params: OperationParamsMap["tradingview-minds"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["tradingview-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsFilters(params?: OperationParamsMap["tradingview-news-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsStory(params: OperationParamsMap["tradingview-news-story"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  optionChain(params: OperationParamsMap["tradingview-option-chain"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  optionExpirations(params: OperationParamsMap["tradingview-option-expirations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screener(params?: OperationParamsMap["tradingview-screener"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screenerFields(params?: OperationParamsMap["tradingview-screener-fields"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screenerIndices(params?: OperationParamsMap["tradingview-screener-indices"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screenerMarkets(params?: OperationParamsMap["tradingview-screener-markets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scripts(params?: OperationParamsMap["tradingview-scripts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  script(params: OperationParamsMap["tradingview-script"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["tradingview-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbol(params: OperationParamsMap["tradingview-symbol"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbolDocuments(params: OperationParamsMap["tradingview-symbol-documents"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbolFinancials(params: OperationParamsMap["tradingview-symbol-financials"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbolForecast(params: OperationParamsMap["tradingview-symbol-forecast"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbolRelated(params: OperationParamsMap["tradingview-symbol-related"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbolTechnicals(params: OperationParamsMap["tradingview-symbol-technicals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["tradingview-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  yieldCurve(params?: OperationParamsMap["tradingview-yield-curve"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  yieldCurveCountries(params?: OperationParamsMap["tradingview-yield-curve-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  brokers(...args: OperationRequestArgs<"tradingview-brokers">): Promise<OperationResponseMap["tradingview-brokers"]>;
  broker(...args: OperationRequestArgs<"tradingview-broker">): Promise<OperationResponseMap["tradingview-broker"]>;
  dividendCalendar(...args: OperationRequestArgs<"tradingview-dividend-calendar">): Promise<OperationResponseMap["tradingview-dividend-calendar"]>;
  earningsCalendar(...args: OperationRequestArgs<"tradingview-earnings-calendar">): Promise<OperationResponseMap["tradingview-earnings-calendar"]>;
  economicCalendar(...args: OperationRequestArgs<"tradingview-economic-calendar">): Promise<OperationResponseMap["tradingview-economic-calendar"]>;
  economicCalendarCountries(...args: OperationRequestArgs<"tradingview-economic-calendar-countries">): Promise<OperationResponseMap["tradingview-economic-calendar-countries"]>;
  economicIndicators(...args: OperationRequestArgs<"tradingview-economic-indicators">): Promise<OperationResponseMap["tradingview-economic-indicators"]>;
  exchanges(...args: OperationRequestArgs<"tradingview-exchanges">): Promise<OperationResponseMap["tradingview-exchanges"]>;
  history(...args: OperationRequestArgs<"tradingview-history">): Promise<OperationResponseMap["tradingview-history"]>;
  ideas(...args: OperationRequestArgs<"tradingview-ideas">): Promise<OperationResponseMap["tradingview-ideas"]>;
  idea(...args: OperationRequestArgs<"tradingview-idea">): Promise<OperationResponseMap["tradingview-idea"]>;
  ideaTags(...args: OperationRequestArgs<"tradingview-idea-tags">): Promise<OperationResponseMap["tradingview-idea-tags"]>;
  ipoCalendar(...args: OperationRequestArgs<"tradingview-ipo-calendar">): Promise<OperationResponseMap["tradingview-ipo-calendar"]>;
  marketList(...args: OperationRequestArgs<"tradingview-market-list">): Promise<OperationResponseMap["tradingview-market-list"]>;
  marketLists(...args: OperationRequestArgs<"tradingview-market-lists">): Promise<OperationResponseMap["tradingview-market-lists"]>;
  minds(...args: OperationRequestArgs<"tradingview-minds">): Promise<OperationResponseMap["tradingview-minds"]>;
  news(...args: OperationRequestArgs<"tradingview-news">): Promise<OperationResponseMap["tradingview-news"]>;
  newsFilters(...args: OperationRequestArgs<"tradingview-news-filters">): Promise<OperationResponseMap["tradingview-news-filters"]>;
  newsStory(...args: OperationRequestArgs<"tradingview-news-story">): Promise<OperationResponseMap["tradingview-news-story"]>;
  optionChain(...args: OperationRequestArgs<"tradingview-option-chain">): Promise<OperationResponseMap["tradingview-option-chain"]>;
  optionExpirations(...args: OperationRequestArgs<"tradingview-option-expirations">): Promise<OperationResponseMap["tradingview-option-expirations"]>;
  screener(...args: OperationRequestArgs<"tradingview-screener">): Promise<OperationResponseMap["tradingview-screener"]>;
  screenerFields(...args: OperationRequestArgs<"tradingview-screener-fields">): Promise<OperationResponseMap["tradingview-screener-fields"]>;
  screenerIndices(...args: OperationRequestArgs<"tradingview-screener-indices">): Promise<OperationResponseMap["tradingview-screener-indices"]>;
  screenerMarkets(...args: OperationRequestArgs<"tradingview-screener-markets">): Promise<OperationResponseMap["tradingview-screener-markets"]>;
  scripts(...args: OperationRequestArgs<"tradingview-scripts">): Promise<OperationResponseMap["tradingview-scripts"]>;
  script(...args: OperationRequestArgs<"tradingview-script">): Promise<OperationResponseMap["tradingview-script"]>;
  search(...args: OperationRequestArgs<"tradingview-search">): Promise<OperationResponseMap["tradingview-search"]>;
  symbol(...args: OperationRequestArgs<"tradingview-symbol">): Promise<OperationResponseMap["tradingview-symbol"]>;
  symbolDocuments(...args: OperationRequestArgs<"tradingview-symbol-documents">): Promise<OperationResponseMap["tradingview-symbol-documents"]>;
  symbolFinancials(...args: OperationRequestArgs<"tradingview-symbol-financials">): Promise<OperationResponseMap["tradingview-symbol-financials"]>;
  symbolForecast(...args: OperationRequestArgs<"tradingview-symbol-forecast">): Promise<OperationResponseMap["tradingview-symbol-forecast"]>;
  symbolRelated(...args: OperationRequestArgs<"tradingview-symbol-related">): Promise<OperationResponseMap["tradingview-symbol-related"]>;
  symbolTechnicals(...args: OperationRequestArgs<"tradingview-symbol-technicals">): Promise<OperationResponseMap["tradingview-symbol-technicals"]>;
  user(...args: OperationRequestArgs<"tradingview-user">): Promise<OperationResponseMap["tradingview-user"]>;
  yieldCurve(...args: OperationRequestArgs<"tradingview-yield-curve">): Promise<OperationResponseMap["tradingview-yield-curve"]>;
  yieldCurveCountries(...args: OperationRequestArgs<"tradingview-yield-curve-countries">): Promise<OperationResponseMap["tradingview-yield-curve-countries"]>;
}
export { TradingViewClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TradingViewClient;
