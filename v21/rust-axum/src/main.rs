use axum::{routing::get, Json, Router};
use serde::Serialize;
use std::net::SocketAddr;
#[derive(Serialize)] struct Health { service: &'static str, version: &'static str, status: &'static str }
#[tokio::main] async fn main() { let app = Router::new().route("/health", get(|| async { Json(Health { service: "mcore-arena-axum-gateway", version: "2.1.0", status: "ok" }) })); let l = tokio::net::TcpListener::bind("127.0.0.1:18091".parse::<SocketAddr>().unwrap()).await.unwrap(); axum::serve(l, app).await.unwrap(); }
