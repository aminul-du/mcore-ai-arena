/// Heuristic only; never a provider quota measurement.
pub fn estimate_tokens(text: &str) -> usize { text.len().div_ceil(4) }
#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn estimate() { assert_eq!(estimate_tokens("hello"), 2); assert_eq!(estimate_tokens(""), 0); }
    #[test] fn unicode() { assert_eq!(estimate_tokens("বাংলা"), 4); }
}
