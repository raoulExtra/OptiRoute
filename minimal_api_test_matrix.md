# Minimal API Test Matrix

## 1. Test Objectives
Validate that the minimal API contract is usable, safe, and traceable for today’s agents.

## 2. Core Test Cases

### TC1 — Valid JSON request
- Input: a well-formed JSON request using the minimal schema
- Expected: HTTP 202 with a valid response object
- Verify: request_id, status, schema_version, policy_version, audit_ref are present

### TC2 — Invalid JSON request
- Input: missing required field or invalid value range
- Expected: HTTP 400 with an error response
- Verify: error_code and message are present

### TC3 — Valid binary request
- Input: a binary-encoded version of the same minimal schema
- Expected: HTTP 202 with equivalent semantics to JSON
- Verify: the same request_id/audit outcome is produced

### TC4 — Malformed binary request
- Input: truncated or corrupted binary payload
- Expected: HTTP 400 or 422 with a clear validation error
- Verify: no unsafe execution or ambiguous result

### TC5 — Idempotent retry
- Input: same request with the same Idempotency-Key
- Expected: same logical outcome without duplicate side effects
- Verify: duplicate processing is prevented

### TC6 — Rate-limit handling
- Input: repeated requests above allowed threshold
- Expected: HTTP 429
- Verify: rate-limit metadata is returned clearly

## 3. Acceptance Rules
The contract is considered testable when all of the above cases produce deterministic and documented behavior.
