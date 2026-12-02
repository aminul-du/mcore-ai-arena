use axum::{routing::get, Json, Router};
use serde_json::json;
use tower_http::services::ServeDir;
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let app = Router::new().route("/api/health", get(|| async { Json(json!({"status":"ok","mode":"isolated development preview; privileged operations disabled"})) })).fallback_service(ServeDir::new("frontend/public/arena-v2"));
    let listener = tokio::net::TcpListener::bind("127.0.0.1:18188").await?;
    axum::serve(listener, app).await?;
    Ok(())
}
