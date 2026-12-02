use axum::{body::Bytes, extract::Path, http::{HeaderMap,Method,StatusCode}, response::{IntoResponse,Response}};
use std::time::Duration;
pub async fn proxy(Path(path): Path<String>, method: Method, headers: HeaderMap, body: Bytes) -> Response {
    let allowed = match path.as_str() {
        "health" => method == Method::GET,
        "workspaces" | "jobs" => method == Method::GET || method == Method::POST,
        "providers" | "ssh/status" | "operations" | "provider-readiness" => method == Method::GET,
        "enterprise/providers" | "enterprise/ssh" => method == Method::GET,
        "enterprise/prepare" => method == Method::POST,
        _ => false,
    };
    if !allowed { return StatusCode::NOT_FOUND.into_response(); }
    if path != "health" && !headers.contains_key("authorization") { return StatusCode::UNAUTHORIZED.into_response(); }
    let client = match reqwest::Client::builder().timeout(Duration::from_secs(10)).redirect(reqwest::redirect::Policy::none()).no_proxy().build() {
        Ok(c) => c, Err(_) => return StatusCode::BAD_GATEWAY.into_response(),
    };
    let mut request = client.request(method, format!("http://127.0.0.1:18191/{}", path));
    for name in ["authorization", "content-type"] {
        if let Some(value) = headers.get(name) { request = request.header(name, value.clone()); }
    }
    match request.body(body).send().await {
        Ok(r) => { let status = r.status(); match r.bytes().await { Ok(b) => (status, [("content-type", "application/json"), ("cache-control", "no-store")], b).into_response(), Err(_) => StatusCode::BAD_GATEWAY.into_response() } },
        Err(_) => StatusCode::BAD_GATEWAY.into_response(),
    }
}
