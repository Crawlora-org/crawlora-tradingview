# TradingView clients for Crawlora

Official Crawlora client packages for the hosted TradingView API. Access 37 API endpoints covering market screeners, symbols and price history, economic calendars, options, and news from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape TradingView locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by TradingView or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/tradingview`](javascript/README.md)
- Python: [`crawlora-tradingview`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-tradingview`](go.mod)
- Ruby: [`crawlora-tradingview`](ruby/README.md)
- Java: [`net.crawlora:crawlora-tradingview:0.1.0`](java/README.md)
- PHP: [`crawlora/tradingview`](php/README.md)
- Rust: [`crawlora-tradingview`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 37 selected public TradingView API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
