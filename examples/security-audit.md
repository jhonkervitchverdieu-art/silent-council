# Security Audit Example

**Prompt**

```text
Run the silent council on this production change. --preset security-audit

The API accepts an uploaded PDF, stores it in an object bucket, extracts text,
then sends the text to a third-party model. Uploaded files are linked by UUID.
Any authenticated user can call the extraction endpoint.
```

**What to look for**

- Object access control and missing tenant or user isolation.
- UUID exposure, enumeration, and URL signing.
- Prompt injection, secret extraction, and unbounded API usage.
- File size, decompression, timeout, and malware controls.

**Next experiment**

Create a threat matrix with one authenticated attacker, one cross-tenant victim,
and one malformed upload. Convert every critical finding into a blocking test.
