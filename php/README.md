# Crawlora TradingView API client for PHP (`crawlora/tradingview`)

This PHP package calls Crawlora's hosted TradingView API at `https://api.crawlora.net/api/v1`. It exposes 37 endpoints covering market screeners, symbols and price history, economic calendars, options, and news. It does not call or scrape TradingView directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-pricing)

## Install

```sh
composer require crawlora/tradingview
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Tradingview\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("tradingview-search", ['q' => 'AAPL']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 37 API operations.

## Supported TradingView API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-tradingview). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-tradingview/blob/main/docs/usage.md).
