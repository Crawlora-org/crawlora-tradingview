import os

from crawlora_tradingview import TradingViewClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TradingViewClient(api_key=api_key) as client:
    search = client.search(q='AAPL')
    print('search', search)
    ideas = client.ideas(symbol='NASDAQ:AAPL')
    print('ideas', ideas)
