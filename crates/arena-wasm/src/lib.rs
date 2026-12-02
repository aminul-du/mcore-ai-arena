use wasm_bindgen::prelude::*;
#[wasm_bindgen]
pub fn estimate_tokens(text: &str) -> usize { arena_core::estimate_tokens(text) }
