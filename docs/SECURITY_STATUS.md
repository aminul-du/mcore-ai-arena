# Security Status
- **Credential Exposure:** Legacy tunnel UUID `ee70463d-b74c-4f11-b2ef-3280f04068b0` had a token exposed in prior session logs; local container retired, credential rotation/revocation and connection hygiene tracked without printing secrets.
- **Service Protection:** MCP (`18089`) requires machine-to-machine authentication before public exposure; Pulse (`18090`) requires identity-based Access protection; Arena (`18088`) preserves public access while guarding admin routes.
- **Secret Hygiene:** Pre-commit and history content scans enforce zero committed secrets.
