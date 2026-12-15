import { TradingViewClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TradingViewClient({ apiKey });

  const search = await client.search({ q: "AAPL" });
  console.log("search", search);
  const ideas = await client.ideas({ symbol: "NASDAQ:AAPL" });
  console.log("ideas", ideas);
