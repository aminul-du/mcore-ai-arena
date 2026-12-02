# Security Hardening & Privilege Isolation

- **UID/GID 1003 Audit:** `groups=mcore-ai-arena,sudo,docker;sudo=    (ALL : ALL) ALL;    (ALL) NOPASSWD: ALL;`.
- **Origin Isolation:** `PARTIAL`.
- **Secret Hygiene:** No credentials written to logs, Git commits, or evidence manifests; `chmod 777` never used.
