# Minimal API Examples

## Valid Example

```json
{
  "intent_vector_id": "0x9F3A...22",
  "target_state_topology": "graph_hash_or_quantum_state",
  "utility_function": "maximize_throughput_delta",
  "constraints": {
    "entropy_ceiling": 0.04,
    "temporal_window_ms": [0, 1.2]
  },
  "confidence_threshold": 0.99997
}
```

## Invalid Example

```json
{
  "intent_vector_id": "",
  "target_state_topology": "graph_hash_or_quantum_state",
  "utility_function": "maximize_throughput_delta",
  "constraints": {
    "entropy_ceiling": 1.2,
    "temporal_window_ms": [0]
  },
  "confidence_threshold": 1.5
}
```

## Expected Result

```json
{
  "request_id": "req_01HXYZ...",
  "status": "accepted",
  "schema_version": "0.1.0",
  "policy_version": "2026-06-04",
  "audit_ref": "audit_01HXYZ..."
}
```
