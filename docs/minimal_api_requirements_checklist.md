# Minimal API Requirements Checklist

## 1. Primary Use Case
Define the single main scenario the minimal API must support.
- Example: submit a structured optimization request from an agent to a decision or planning service.

## 2. Minimal Request Schema
Specify the smallest request format that still provides real value.
- Required fields:
  - intent_vector_id
  - target_state_topology
  - utility_function
  - constraints
  - confidence_threshold
- Optional fields:
  - caller metadata
  - explanation hint
  - request tags

## 3. Validation Rules
Define exact validation behavior.
- Reject unknown fields unless explicitly allowed.
- Enforce type rules for strings, numbers, and arrays.
- Enforce minimum and maximum bounds for confidence and timing values.
- Reject malformed or unsafe input before execution.

## 4. Response Contract
Define the minimal response shape.
- request_id
- status
- schema_version
- policy_version
- audit_ref
- result_uri (optional)

## 5. Audit and Traceability
Define the minimum audit record.
- request ID
- timestamp
- caller or agent ID
- input hash
- response hash
- schema version
- policy version
- decision outcome
- safety/compliance flags

## 6. Transport and Compatibility
Define how the API behaves across formats.
- JSON for human-readable debugging
- binary for high-performance transport
- equivalent semantics between both forms
- fallback path for unsupported or malformed binary payloads

## 7. Operational Rules
Define the non-functional requirements.
- idempotency key support
- rate limiting
- retry behavior
- timeout and cancellation expectations
- malformed request error handling

## 8. Acceptance Criteria
The minimal API is ready when:
- the request schema is minimal and testable
- validation rules are explicit
- audit data is generated for every accepted request
- JSON and binary forms are both supported
- the contract is usable by today’s agents without over-design
