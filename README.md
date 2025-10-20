# AetherRecon

AetherRecon is a high-performance, async, cross-cloud attack surface mapper focused on **read-only discovery**.  
It uses an adapter plugin architecture (Shodan, AWS, DNS) and an async pipeline for fast aggregation.

Key features:
- Async adapters (aiohttp) and safe AWS integration via executor.
- Token-bucket async rate limiter.
- Caching to avoid repeated calls during development.
- JSON & CSV reporters, Docker, CI.

Security: safe read-only discovery only. Don’t run against assets you don’t own or have permission to test.

Quickstart (local):
1. Copy `.env.example` → `.env` and set values.
2. Create venv & install:
