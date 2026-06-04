# User Stories and Use Cases

## User Stories

### Primary Actors
1. **Agent System** - Autonomous AI agent making decisions
2. **Agent Developer** - Builds and maintains agent workflows
3. **Operator/SRE** - Monitors and audits agent behavior
4. **API Client** - External system integrating with the API

---

### Story 1: Goal Submission
**As an** Agent System  
**I want to** submit a goal with context for processing  
**So that** I can receive a structured decision or action plan

**Acceptance Criteria:**
- Send request with `intent`, `goal`, `context`, `schema_version`
- Receive 200 response with `request_id`, `outcome`, `result`
- Request is logged in audit trail

---

### Story 2: Constraint-Based Optimization
**As an** Agent Developer  
**I want to** specify constraints and confidence thresholds  
**So that** the API returns solutions within my requirements

**Acceptance Criteria:**
- Include `constraints` array (max 32 items, max 256 chars each)
- Set `confidence_threshold` (0.0-1.0, default 0.5)
- Response respects all constraints
- Response includes confidence level achieved

---

### Story 3: Authentication and Authorization
**As an** API Client  
**I want to** authenticate with JWT tokens  
**So that** I can securely access the API

**Acceptance Criteria:**
- Send valid JWT in Authorization header
- Receive 401 for missing/invalid token
- Receive 403 for insufficient scope
- Token includes caller_id in audit record

---

### Story 4: Audit Trail Access
**As an** Operator/SRE  
**I want to** retrieve audit records by request_id  
**So that** I can debug and verify agent decisions

**Acceptance Criteria:**
- Query audit log by `request_id`
- Retrieve all audit fields (timestamp, caller_id, input_hash, outcome)
- Filter by `timestamp` range
- Filter by `caller_id`

---

### Story 5: Rate Limit Handling
**As an** Agent System  
**I want to** handle rate limiting gracefully  
**So that** I can continue operating under load

**Acceptance Criteria:**
- Receive 429 with `retry-after` header when limit exceeded
- Implement exponential backoff
- Max 100 requests/minute per caller_id
- Retry succeeds after backoff period

---

### Story 6: Error Response Handling
**As an** Agent Developer  
**I want to** receive structured error responses  
**So that** I can handle failures programmatically

**Acceptance Criteria:**
- All errors include `error` and `details` fields
- Response includes `request_id` when available
- Response includes `timestamp`
- Parseable error format for logging

---

### Story 7: Transport Compatibility
**As an** Agent Developer  
**I want to** use JSON transport by default  
**So that** I can integrate quickly with existing systems

**Acceptance Criteria:**
- Send `Content-Type: application/json`
- Receive JSON response
- Optionally use binary format for performance
- Fallback to JSON on error responses

---

### Story 8: Input Validation
**As an** Agent Developer  
**I want to** receive clear validation errors  
**So that** I can fix malformed requests quickly

**Acceptance Criteria:**
- Receive 400 for missing required fields
- Error details identify the problematic field
- Error details explain the constraint violated
- Valid requests with optional fields omitted work correctly

---

## Use Cases

### UC-001: Process Optimization Request
**Actor:** Agent System  
**Precondition:** Valid authentication token  
**Scenario:**
1. Agent constructs optimization request with goal and constraints
2. POST request to `/api/v1/process` with JSON body
3. API validates request structure
4. API processes optimization within constraints
5. API returns result with confidence score
6. API logs audit record

**Postcondition:** Decision recorded in audit trail

---

### UC-002: Handle Validation Failure
**Actor:** Agent System  
**Scenario:**
1. Agent sends request with invalid intent format
2. API returns 400 with field-specific error
3. Agent logs error and notifies developer
4. Agent corrects request and retries

**Postcondition:** Error handled without audit record creation

---

### UC-003: Rate Limit Recovery
**Actor:** Agent System  
**Scenario:**
1. Agent sends 101st request within minute
2. API returns 429 with `retry-after: 30`
3. Agent waits 30 seconds
4. Agent retries with exponential backoff
5. Request succeeds

**Postcondition:** Rate limit respected, operation completes

---

### UC-004: Audit Investigation
**Actor:** Operator/SRE  
**Scenario:**
1. Operator receives alert about unexpected decision
2. Query audit log by `request_id`
3. Retrieve input_hash and response_hash
4. Verify integrity of recorded data
5. Document findings

**Postcondition:** Decision traceability confirmed

---

### UC-005: Schema Evolution
**Actor:** Agent Developer  
**Scenario:**
1. New API version `v2` released
2. Update client to send `schema_version: v2`
3. API processes with new rules
4. Old clients continue using `v1`
5. Gradual migration without downtime

**Postcondition:** Backward compatibility maintained

---

### UC-006: Security Incident Response
**Actor:** Operator/SRE  
**Scenario:**
1. Detect potential XSS attempt in logs
2. Query audit for `safety_flags` containing "xss"
3. Review flagged requests
4. Update safety rules
5. Retrain filters

**Postcondition:** Security posture improved

---

## Non-Functional Scenarios

### NFR-001: High Throughput Processing
**Precondition:** System under moderate load  
**Metric:** 95th percentile response < 500ms  
**Metric:** 100+ RPS sustained

### NFR-002: Failure Recovery
**Precondition:** Server restart  
**Scenario:** Audit log persists, rate limits reset cleanly  
**Metric:** No data loss, graceful degradation

### NFR-003: Memory Efficiency
**Precondition:** Processing large context objects  
**Metric:** < 100KB heap per request  
**Metric:** No memory leaks under sustained load