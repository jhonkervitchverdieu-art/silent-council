# Code Review Example

**Prompt**

```text
Run the silent council on this pull request. --preset code-review

The change adds POST /exports to export all invoices as CSV.
It reads a tenant ID from the request body and does not set a row limit.
The export runs synchronously and the response exposes the generated storage path.
```

**What to look for**

- Authorization derived from the authenticated tenant, never the request body.
- Pagination, streaming, limits, timeouts, and background-job behavior.
- Whether storage paths leak tenant data or become publicly accessible.
- Idempotency, retry behavior, partial failures, and audit logs.

**Next experiment**

Write tests for cross-tenant access, unauthenticated access, empty results,
oversized exports, and repeated retries before merging the endpoint.
