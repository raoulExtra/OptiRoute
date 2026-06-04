# API Specification for Story 1

## Request Schema
```json
{
  "intent": "solve",
  "goal": "Optimize resource allocation",
  "context": {
    "resources": 100,
    "deadline": "2026-06-05T00:00:00Z"
  },
  "schema_version": "v1",
  "constraints": ["budget > 0", "timeline < 72h"],
  "confidence_threshold": 0.75
}
```

## Response Schema
```json
{
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "outcome": "success",
  "result": {
    "status": "completed",
    "confidence": 0.85,
    "data": { "allocation": "optimal" }
  },
  "timestamp": "2026-06-04T07:47:08Z"
}
```

## Endpoints
- POST `/api/v1/process` - Submit goal for processing
- GET `/api/v1/audit/{request_id}` - Retrieve decision history