# API v1 - Minimal Version

## Simplest Possible Request
```json
{
  "intent": "solve",
  "goal": "Find the best path",
  "context": {},
  "schema_version": "v1"
}
```

## Simplest Possible Response
```json
{
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "outcome": "success",
  "result": {
    "status": "completed",
    "result_location": "/api/v1/results/550e8400-e29b-41d4-a716-446655440000"
  },
  "timestamp": "2026-06-04T07:50:00Z"
}
```

## Required Fields Only
- `intent` (string): "solve", "optimize", or "decide"
- `goal` (string): The objective
- `context` (object): Empty object `{}` for minimal
- `schema_version` (string): "v1"

## No Optional Fields
- No `constraints`
- No `confidence_threshold`
- No extra context data
- No authentication required (for initial prototype)