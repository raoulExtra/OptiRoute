# Minimal API Validation Checklist

## 1. Contract Validation
- The OpenAPI draft parses successfully.
- The endpoint /v1/requests exists.
- The request schema contains the five core fields:
  - intent_vector_id
  - target_state_topology
  - utility_function
  - constraints
  - confidence_threshold

## 2. Request Validation
- Missing required fields return HTTP 400.
- Empty string values for required fields return HTTP 400.
- Out-of-range confidence_threshold values return HTTP 422.
- Out-of-range entropy_ceiling values return HTTP 422.
- temporal_window_ms must contain exactly two numeric values and return HTTP 422 if not.

## 3. Response Validation
- A valid request returns HTTP 202.
- The response contains:
  - request_id
  - status
  - schema_version
  - policy_version
  - audit_ref
- An invalid request returns an ErrorResponse with error_code and message.

## 4. Idempotency and Safety
- Reusing the same Idempotency-Key does not create duplicate side effects.
- Malformed or corrupted binary input is rejected safely.
- Unknown fields are rejected by the schema.

## 5. Expected Outcomes
- JSON and binary forms are semantically equivalent for accepted requests.
- Failures are deterministic and documented.
- The contract is suitable for a first implementation prototype.
