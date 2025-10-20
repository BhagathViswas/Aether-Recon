# AetherRecon architecture (summary)

- `cli` -> `app.run_sync` -> `container.build_container` -> adapters list
- `pipeline.discover.run_discovery` runs adapters concurrently with a semaphore
  and caches results.
- Adapters: `DNSAdapter` (sync run in executor), `AsyncShodanAdapter` (aiohttp), `AWSAdapter` (boto3 via executor).
- Reporters produce JSON/CSV.
- Rate-limiter implemented in `AsyncRateLimiter`.
- Extensibility: add new adapter by implementing `BaseAdapter` and register in `container.build_container`.
