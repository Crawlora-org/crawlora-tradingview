# Crawlora TradingView Go client

Go client for the Crawlora TradingView API.
Current module version: `0.1.0`.

```sh
go get github.com/Crawlora-org/crawlora-tradingview@latest
```

```go
package main

import (
	"context"
	"fmt"

	"github.com/Crawlora-org/crawlora-tradingview"
)

func main() {
	client := tradingview.NewClient("your-crawlora-api-key")
	defer client.Close()
	result, err := client.Call(context.Background(), "tradingview-search", tradingview.Params{"q": "AAPL"})
	if err != nil {
		panic(err)
	}
	fmt.Println(result)
}
```

The client exposes `37` TradingView operation IDs through `OperationIDs` and direct methods for the selected operations. `Call` accepts a `Params` map and enforces this module's operation allowlist. Set `BaseURL`, `Timeout`, or `HTTPClient` on `Client` to customize requests. Text transcript/feed responses are returned as strings; JSON responses are decoded into Go values.

API keys can be passed to `NewClient` or supplied with `CRAWLORA_API_KEY`. The only default request destination is Crawlora's hosted API at `https://api.crawlora.net/api/v1`.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-go-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-go-console) to get an API key. See the [API documentation](https://crawlora.net/docs?utm_source=pkg.go.dev&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-go-api-docs) or visit [the general Go SDK](https://github.com/Crawlora-org/crawlora-go-sdk) for shared API-key setup.
