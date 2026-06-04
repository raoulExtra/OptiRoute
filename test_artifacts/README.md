# Test Artifacts Index

## Overview
This directory contains test artifacts for the Minimal Radical Agent API TDD phase.

## Files

### 1. request_validation_cases.json
Contains all request validation test cases:
- 4 valid request examples (minimal, full, unicode, long keys)
- 19 invalid request examples covering:
  - Missing required fields
  - Empty strings
  - Length violations
  - Invalid characters
  - Type mismatches
  - Nested objects in context
  - Invalid confidence thresholds
  - Constraint array violations

### 2. response_templates.json
Contains response templates and error cases:
- 9 success/error response templates with status codes
- 2 additional error response cases
- Covers all HTTP status codes: 200, 400, 401, 403, 415, 429, 500, 503, 504

### 3. performance_requirements.json
Non-functional performance requirements:
- Validation: <10ms
- Response times: p50=100ms, p95=500ms, p99=1000ms
- Throughput: ≥100 RPS
- Load tests: baseline (10 concurrent) and peak (100 concurrent)
- Stress test: rate limit verification at 200 RPS
- Memory: ≤100KB per request
- Concurrency: ≥1000 connections

### 4. audit_requirements.json
Audit trail test cases:
- 7 test cases for audit record creation
- Required audit fields verification
- Input/output hash verification
- Timestamp and ID format validation
- Outcome values validation
- Safety flags verification
- Storage requirements: 90-day retention, 99.9% availability

### 5. non_functional_test_cases.json
Security and edge case tests:
- 7 security test cases (auth, tokens, XSS, SQL injection)
- 3 transport test cases (content types)
- 10 edge case tests (nulls, booleans, unicode, emojis, whitespace, arrays)

### 6. functional_requirements_mapping.json
Maps each functional requirement to test cases:
- 15 requirements mapped to test IDs
- Links test files to requirements
- Defines acceptance criteria

### 7. functional_requirements.json
Detailed functional requirement specifications:
- 15 requirements with priority levels
- Acceptance criteria for each
- Links to test artifacts

### 8. TEST_EXECUTION_PLAN.md
Test execution guidance:
- Test suite organization by category
- Execution order
- Pass criteria

### 9. error_response_cases.json
Error response test cases:
- 10 malformed JSON scenarios
- Empty/null body cases
- Wrong root type cases
- Duplicate keys and Unicode BOM cases

### 10. integration_test_scenarios.json
End-to-end integration test scenarios:
- 6 complete workflow tests
- Happy path, validation failure, auth failure, rate limit
- Step-by-step execution guidance

### 11. user_stories_and_use_cases.md
User stories and use cases:
- 8 user stories covering agents, developers, operators
- 6 detailed use cases with preconditions/scenarios
- Non-functional scenarios for performance/security

## Usage
Run tests by iterating through each JSON file and validating against the API implementation.