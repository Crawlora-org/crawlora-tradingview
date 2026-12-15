# Crawlora TradingView API client for Ruby (`crawlora-tradingview`)

This Ruby gem calls Crawlora's hosted TradingView API at `https://api.crawlora.net/api/v1`. It exposes 37 endpoints covering market screeners, symbols and price history, economic calendars, options, and news; it does not call or scrape TradingView directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-pricing)

## Install

```ruby
gem "crawlora-tradingview"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/tradingview"

client = Crawlora::Tradingview::Client.new
result = client.request("tradingview-search", JSON.parse("{\"q\": \"AAPL\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 37 API operations.

```ruby
client = Crawlora::Tradingview::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported TradingView API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-tradingview) for account setup, the API operation reference, and release history.
