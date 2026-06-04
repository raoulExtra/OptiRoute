# Test Artifacts Index

## Directory Structure
```
tests/
├── README.md                       # This file
├── TEST_EXECUTION_PLAN.md          # Execution guidance
├── validation/
│   ├── request_validation_cases.json
│   └── error_response_cases.json
├── responses/
│   └── response_templates.json
├── audit/
│   └── audit_requirements.json
├── integration/
│   └── integration_test_scenarios.json
├── functional_requirements.json
├── functional_requirements_mapping.json
├── non_functional_test_cases.json
├── performance_requirements.json
```

## Overview
This directory contains test artifacts for the Minimal Radical Agent API TDD phase.

## Files

### 1. validation/request_validation_cases.json
Contains all request validation test cases:
- 4 valid request examples (minimal, full, unicode, long keys)
- 20 invalid request examples covering:
  - Missing required fields
  - Empty strings
  - Length violations
  - Invalid characters
  - Type mismatches
  - Nested objects/arrays in context
  - Invalid confidence thresholds
  - Constraint array violations

### 2. validation/error_response_cases.json
Error response test cases:
- 10 malformed JSON scenarios
- Empty/null body cases
- Wrong root type cases

### 3. responses/response_templates.json
Contains response templates and error cases:
- 9 success/error response templates with status codes
- 2 additional error response cases
- Covers all HTTP status codes: 200, 400, 401, 403, 415, 429, 500, 503, 504

### 4. audit/audit_requirements.json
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

### 9. integration/integration_test_scenarios.json
End-to-end integration test scenarios:
- 6 complete workflow tests
- Happy path, validation failure, auth failure, rate limit
- Step-by-step execution guidance

## Usage
Run tests by iterating through each JSON file and validating against the API implementation.