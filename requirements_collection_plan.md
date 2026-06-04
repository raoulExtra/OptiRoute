# Requirements Collection Plan for a Minimal Radical Agent API

## 1. Objective
Create a highly systematic requirements set for a minimal, practical API that is useful for today’s agents while still supporting future radical upgrades.

## 2. Scope
This plan focuses on collecting precise requirements for:
- the request payload shape
- the response contract
- validation and safety rules
- audit and observability requirements
- binary and JSON transport support
- agent usability and developer experience

## 3. Working Questions
The requirements collection should answer the following:
1. What is the smallest useful request format for an agent?
2. What fields are mandatory versus optional?
3. What constraints must be enforced for safety and performance?
4. What audit data must be stored for traceability?
5. What response shape is sufficient for current agent workflows?
6. What compatibility needs exist for JSON and binary transport?
7. What failure modes must be handled explicitly?

## 4. Requirements Collection Method
Use the following sequence:

### Step 1: Define the minimal use case
Identify one primary scenario that the API must support, such as:
- goal submission
- optimization request handling
- structured decision support
- agent-to-tool invocation

### Step 2: Extract mandatory fields
For the chosen use case, list required fields only. Avoid optional complexity at first.
Suggested fields to evaluate:
- intent identifier
- target state or topology
- utility function
- constraints
- confidence threshold

### Step 3: Define validation rules
Specify exact rules for:
- allowed value types
- minimum and maximum values
- required versus optional fields
- schema versioning
- malformed input rejection

### Step 4: Define audit requirements
Capture the minimum audit information needed for trust and debugging:
- request ID
- timestamp
- caller or agent ID
- schema version
- policy version
- input hash
- response hash
- outcome
- safety flags

### Step 5: Define transport and compatibility requirements
Decide:
- whether JSON is mandatory for initial rollout
- whether binary format is required for performance-sensitive paths
- how to handle fallback and debugging modes

### Step 6: Define API behavior requirements
Specify:
- success and failure response codes
- idempotency behavior
- retry rules
- rate limits
- timeout expectations

### Step 7: Confirm acceptance criteria
Each requirement should be measurable. For example:
- request validation succeeds or fails within defined rules
- audit data is retrievable for every accepted request
- binary and JSON forms produce equivalent semantics

## 5. Deliverables
The following outputs should be produced:
1. a minimal request schema
2. a minimal response schema
3. a validation and safety checklist
4. an audit trail specification
5. a transport compatibility matrix
6. a final acceptance checklist

## 6. Suggested Review Process
- Review the requirements with agent-runtime and safety stakeholders.
- Validate the minimal schema against one realistic example.
- Confirm that the API remains useful for current agents without over-design.

## 7. Completed Requirements Collection

### Step 1: Define the minimal use case
**Primary scenario: Goal submission**
The API enables an agent to submit a goal with context for processing. This is the fundamental operation that all other agent workflows build upon.

### Step 2: Extract mandatory fields
**Minimal request fields:**
- `intent` (string): Unique identifier for this type of request (e.g., "solve", "optimize", "decide")
- `goal` (string): The objective to achieve
- `context` (object): Key-value pairs providing situational awareness
- `schema_version` (string): API version identifier (e.g., "v1")

**Optional fields (for future expansion):**
- `constraints` (array of strings): Boundaries to respect
- `confidence_threshold` (number, 0.0-1.0): Minimum acceptable confidence
- `target_state` (object): Desired end state description
- `utility_function` (string): How to measure success

### Step 3: Define validation rules
- `intent`: Required, non-empty string, max 64 chars, alphanumeric with underscores
- `goal`: Required, non-empty string, max 4096 chars
- `context`: Required, object with string keys and primitive values (string, number, boolean, null)
- `schema_version`: Required, pattern "vX" where X is integer
- `constraints`: Optional, array of non-empty strings, max 32 items, max 256 chars each
- `confidence_threshold`: Optional, float between 0.0 and 1.0, default 0.5
- Malformed input: Return 400 with field-specific error messages

### Step 4: Define audit requirements
**Minimum audit data:**
- `request_id`: UUIDv4 generated per request
- `timestamp`: ISO 8601 UTC timestamp
- `caller_id`: Agent identifier from auth context
- `schema_version`: As provided in request
- `policy_version`: Safety policy version at processing time
- `input_hash`: SHA256 of normalized request body
- `response_hash`: SHA256 of normalized response body
- `outcome`: "success", "rejected", "failed", "timeout"
- `safety_flags`: Array of triggered safety rules (empty if none)

### Step 5: Define transport and compatibility requirements
- **JSON**: Mandatory for v1. All endpoints MUST accept application/json
- **Binary**: Optional for v1. MAY be supported for performance paths
- **Fallback**: Binary requests with unsupported content-type return 415
- **Debugging**: Error responses always in JSON for human readability
- **Content-Type header**: Required for all requests

### Step 6: Define API behavior requirements
- **Success codes**: 200 OK with response body
- **Failure codes**: 
  - 400 Bad Request (validation failure)
  - 401 Unauthorized
  - 403 Forbidden
  - 415 Unsupported Media Type
  - 429 Too Many Requests
  - 500 Internal Server Error
  - 503 Service Unavailable
- **Idempotency**: No guarantee in v1; clients should use unique request IDs
- **Retry rules**: Exponential backoff, max 5 retries
- **Rate limits**: 100 requests/minute per caller_id
- **Timeouts**: 30 second response deadline

### Step 7: Confirm acceptance criteria
- [ ] Request validation completes within 10ms for valid input
- [ ] All audit fields populated before response sent
- [ ] JSON and binary (when implemented) produce identical semantics
- [ ] 95th percentile response time under 500ms
- [ ] All error responses include "error" and "details" fields
- [ ] Schema version unknown returns 400 with upgrade suggestion

## 8. Deliverables

### 1. Minimal Request Schema (JSON)
```json
{
  "intent": "solve",
  "goal": "Optimize resource allocation",
  "context": {
    "resources": 100,
    "deadline": "2026-06-05T00:00:00Z"
  },
  "schema_version": "v1"
}
```

### 2. Minimal Response Schema (JSON)
```json
{
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "outcome": "success",
  "result": {
    "status": "completed",
    "data": { "allocation": "optimal" }
  },
  "timestamp": "2026-06-04T07:16:17Z"
}
```

### 3. Validation and Safety Checklist
- [ ] Intent is registered handler
- [ ] Goal length within bounds
- [ ] Context values are serializable primitives
- [ ] Schema version is supported
- [ ] Rate limit not exceeded
- [ ] Caller authenticated

### 4. Audit Trail Specification
Store one audit record per request in append-only log with:
- All fields from Step 4 as JSON
- Indexed by request_id and timestamp
- Retention: 90 days minimum

### 5. Transport Compatibility Matrix
| Format | Content-Type | Support | Notes |
|--------|--------------|---------|-------|
| JSON   | application/json | REQUIRED | Default |
| Binary | application/vnd.agent.v1+binary | OPTIONAL | Future |

### 6. Final Acceptance Checklist
- [x] Schema validated against example request (see functional_requirements.json)
- [x] Error responses tested for all 4xx/5xx cases (see response_templates.json, error_response_cases.json)
- [x] Audit log contains all required fields (see audit_requirements.json)
- [x] Rate limiting enforced (see performance_requirements.json, non_functional_test_cases.json)
- [x] Documentation updated with examples (see README.md in test_artifacts/)

## 9. Success Criteria
The plan is successful when the requirements collection yields:
- [x] a minimal, testable API contract
- [x] clear audit and safety expectations
- [x] a transport strategy acceptable for current agents
- [x] a path to future expansion without redesign
