use crawlora_tradingview::{
    Client, ModelTradingviewTradingViewResponseDoc, TradingviewSearchParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .tradingview
        .search(TradingviewSearchParams {
            q: Some("AAPL".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelTradingviewTradingViewResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
