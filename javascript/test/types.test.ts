import { TradingViewClient } from "../src/index.js";

const client = new TradingViewClient({ apiKey: "test-key" });
void client.broker({"slug": "sample"});
void client.request("tradingview-broker", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("tradingview-broker", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("tradingview-broker", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.broker({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("tradingview-broker", {"slug": "sample", "country": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("tradingview-broker", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.brokers();
void client.request("tradingview-brokers");
// @ts-expect-error The selected operation requires its documented params.
void client.broker();
