# Local-First AI Gateway & Companion Security Guardrails

1. Encrypt synced user data client-side with PBKDF2-HMAC-SHA256 + AES-GCM-256 (with owner AAD) and `X-Revision` optimistic locking before upload; never store plaintext passwords or third-party API keys on sync servers.
2. Restrict upstream AI calls to an explicit official endpoint allowlist with `redirect: 'error'`, exact HTTPS `ALLOWED_ORIGINS` (no wildcards), response secret-echo rejection, and classified `429` cooldowns without blind auto-retry storms.
3. Keep Edge Worker and self-hosted Node.js SQLite sync backends backed by a single shared `fetch(request, env)` implementation, enforcing streaming body size limits even when `Content-Length` is absent.
4. Bind local companion servers strictly to `127.0.0.1`, validate exact `Host` headers against DNS rebinding, guard static files with `realpathSync`, redact tokens before UI/export output, and auto-pause SSE timers when no clients are connected.
5. Lock native `WKWebView` shells to loopback navigation (`NSAllowsLocalNetworking` only) and never register OS login/auto-launch persistence without explicit user approval and an uninstall path.
