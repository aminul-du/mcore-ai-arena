mod workspace_proxy;
use axum::{routing::get, Json, Router};
use serde_json::json;
use tower_http::services::ServeDir;
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let app = Router::new().route("/api/health", get(|| async { Json(json!({"status":"ok","mode":"isolated development preview; privileged operations disabled"})) })).route("/workspace-api/{*path}", axum::routing::any(workspace_proxy::proxy)).fallback_service(ServeDir::new("frontend/public/arena-v2"));
    let listener = tokio::net::TcpListener::bind(("127.0.0.1", std::env::var("ARENA_PORT").ok().and_then(|p| p.parse::<u16>().ok()).unwrap_or(18188))).await?;
    axum::serve(listener, app).await?;
    Ok(())
}
