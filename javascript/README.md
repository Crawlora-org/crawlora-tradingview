# @crawlora-org/tradingview — TradingView API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted TradingView API.
It exposes 37 API endpoints for market screeners, symbols and price history, economic calendars, options, and news through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-homepage). It does not run a browser or scrape TradingView locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by TradingView or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-pricing)

## Install

```sh
npm install @crawlora-org/tradingview
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { TradingViewClient } from "@crawlora-org/tradingview";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TradingViewClient({ apiKey });
const result1 = await client.search({ q: "AAPL" });
console.log(result1);
const result2 = await client.ideas({ symbol: "NASDAQ:AAPL" });
console.log(result2);
```

The client also exports `Client` as an alias for `TradingViewClient`. Operation
methods are available directly in camelCase and through the `tradingview`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported TradingView API endpoints

This package exposes each route below as a direct method and through the `tradingview` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/tradingview/brokers` | `tradingview-brokers` | List TradingView brokers |
| `GET` | `/tradingview/brokers/detail` | `tradingview-broker` | Get a TradingView broker profile |
| `GET` | `/tradingview/dividend-calendar` | `tradingview-dividend-calendar` | Get the TradingView dividend calendar |
| `GET` | `/tradingview/earnings-calendar` | `tradingview-earnings-calendar` | Get the TradingView earnings calendar |
| `GET` | `/tradingview/economic-calendar` | `tradingview-economic-calendar` | Get the TradingView economic calendar |
| `GET` | `/tradingview/economic-calendar/countries` | `tradingview-economic-calendar-countries` | List TradingView calendar countries |
| `GET` | `/tradingview/economic-indicators` | `tradingview-economic-indicators` | Get TradingView economic indicators |
| `GET` | `/tradingview/exchanges` | `tradingview-exchanges` | List TradingView exchanges |
| `GET` | `/tradingview/history` | `tradingview-history` | Get TradingView price history |
| `GET` | `/tradingview/ideas` | `tradingview-ideas` | List TradingView ideas |
| `GET` | `/tradingview/ideas/detail` | `tradingview-idea` | Get a TradingView idea |
| `GET` | `/tradingview/ideas/tags` | `tradingview-idea-tags` | List TradingView idea tags |
| `GET` | `/tradingview/ipo-calendar` | `tradingview-ipo-calendar` | Get the TradingView IPO calendar |
| `GET` | `/tradingview/market-list` | `tradingview-market-list` | Get a TradingView market list |
| `GET` | `/tradingview/market-lists` | `tradingview-market-lists` | List TradingView market lists |
| `GET` | `/tradingview/minds` | `tradingview-minds` | List TradingView minds for a symbol |
| `GET` | `/tradingview/news` | `tradingview-news` | List TradingView news |
| `GET` | `/tradingview/news/filters` | `tradingview-news-filters` | List TradingView news filters |
| `GET` | `/tradingview/news/story` | `tradingview-news-story` | Get a TradingView news story |
| `GET` | `/tradingview/options/chain` | `tradingview-option-chain` | Get a TradingView option chain |
| `GET` | `/tradingview/options/expirations` | `tradingview-option-expirations` | List TradingView option expirations |
| `GET` | `/tradingview/screener` | `tradingview-screener` | Screen markets on TradingView |
| `GET` | `/tradingview/screener/fields` | `tradingview-screener-fields` | List TradingView screener fields |
| `GET` | `/tradingview/screener/indices` | `tradingview-screener-indices` | List TradingView screener indices |
| `GET` | `/tradingview/screener/markets` | `tradingview-screener-markets` | List TradingView screener markets |
| `GET` | `/tradingview/scripts` | `tradingview-scripts` | List TradingView Pine scripts |
| `GET` | `/tradingview/scripts/detail` | `tradingview-script` | Get a TradingView Pine script |
| `GET` | `/tradingview/search` | `tradingview-search` | Search TradingView symbols |
| `GET` | `/tradingview/symbol` | `tradingview-symbol` | Get TradingView symbol data |
| `GET` | `/tradingview/symbol/documents` | `tradingview-symbol-documents` | List TradingView company documents |
| `GET` | `/tradingview/symbol/financials` | `tradingview-symbol-financials` | Get TradingView financial statements |
| `GET` | `/tradingview/symbol/forecast` | `tradingview-symbol-forecast` | Get TradingView analyst forecasts |
| `GET` | `/tradingview/symbol/related` | `tradingview-symbol-related` | List instruments related to a TradingView symbol |
| `GET` | `/tradingview/symbol/technicals` | `tradingview-symbol-technicals` | Get TradingView technical indicators |
| `GET` | `/tradingview/user` | `tradingview-user` | Get a TradingView user profile |
| `GET` | `/tradingview/yield-curve` | `tradingview-yield-curve` | Get a TradingView government yield curve |
| `GET` | `/tradingview/yield-curve/countries` | `tradingview-yield-curve-countries` | List TradingView yield curve countries |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
