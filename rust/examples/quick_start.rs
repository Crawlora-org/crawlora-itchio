use crawlora_itchio::{Client, ItchioSearchParams, ModelItchioSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .itchio
        .search(ItchioSearchParams {
            q: Some("Celeste".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelItchioSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
