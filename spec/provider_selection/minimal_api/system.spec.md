# Provider Selection System Specification

The Provider Selection System routes optimization requests to the most appropriate computational provider based on intent, topology, and confidence requirements. It uses a weighted scoring algorithm to select providers and returns only the final result to agents.

## Core Data Models

### SelectionCriteria

```python
@dataclass
class SelectionCriteria:
    intent_vector_id: str           # Stable identifier for intent classification
    target_state_topology: str      # "graph" | "quantum" | "hybrid"
    utility_function: str           # Optimization objective name
    constraints: Dict[str, Any]     # {entropy_ceiling, temporal_window_ms, ...}
    confidence_threshold: float     # Required confidence (0.0-1.0)
    constraint_handlers: List[str]  # Required constraint handlers (e.g., "google-calendar-v3")
```

### ProviderCapability

```python
@dataclass
class ProviderCapability:
    name: str
    description: str
    supported_intents: List[str]
    supported_topologies: List[str]
    max_entropy_ceiling: float
    min_confidence_threshold: float
    latency_ms: int
    throughput_ops: int
    reliability_score: float
    tags: List[str]
    constraint_handlers: Dict[str, List[str]]  # {handler_type: [supported_handlers]}
```

### ProviderMatchResult

```python
@dataclass
class ProviderMatchResult:
    provider_id: str
    score: float                    # 0.0-1.0 ranking score
    reason: str                     # Why this provider was selected
```

## Selection Algorithm

### Eligibility Rules

A provider is **eligible** if ALL conditions pass:

| Condition | Formula |
|-----------|---------|
| Intent match | `utility_function in provider.supported_intents` OR `intent_vector_id matches` |
| Topology support | `target_state_topology in provider.supported_topologies` |
| Entropy constraint | `constraints.entropy_ceiling <= provider.max_entropy_ceiling` |
| Confidence requirement | `confidence_threshold <= provider.min_confidence_threshold` |
| Status check | `provider.status == ProviderStatus.ONLINE` |
| Constraint handler support | `ALL constraint_handlers IN provider.constraint_handlers[type]` |

### Scoring Formula

```
score = (
    0.4 * intent_match_score +
    0.3 * topology_match_score +
    0.2 * confidence_margin +
    0.1 * inverse_latency
)
```

Where:
- `intent_match_score` = 1.0 if exact match, 0.5 if partial, 0.0 otherwise
- `topology_match_score` = 1.0 if primary, 0.7 if secondary, 0.3 if tertiary
- `confidence_margin` = `provider.min_confidence_threshold - confidence_threshold`
- `inverse_latency` = `1.0 - (provider.latency_ms / 1000.0)`

## Provider Registry

### Default Providers Configuration

```yaml
providers:
  openai-gpt4:
    id: openai-gpt4
    name: OpenAI GPT-4
    endpoint: https://api.openai.com/v1/chat/completions
    status: ONLINE
    capability:
      name: Graph Optimization Engine
      description: High-performance optimization with GPT-4 for graph-based problems
      supported_intents: [solve, optimize, decide]
      supported_topologies: [graph, hybrid]
      max_entropy_ceiling: 0.1
      min_confidence_threshold: 0.99
      latency_ms: 50
      throughput_ops: 1000
      reliability_score: 0.995
      tags: [production, optimized, graph-primary]
      constraint_handlers:
        calendar: [google-calendar-v3, microsoft-graph-v1, caldav-v2]

  azure-openai:
    id: azure-openai
    name: Azure OpenAI
    endpoint: https://your-resource.openai.azure.com/
    status: ONLINE
    capability:
      name: Enterprise Graph Engine
      description: Enterprise-grade optimization with Azure OpenAI for graph topologies
      supported_intents: [solve, optimize, decide, analyze]
      supported_topologies: [graph, quantum, hybrid]
      max_entropy_ceiling: 0.05
      min_confidence_threshold: 0.999
      latency_ms: 100
      throughput_ops: 5000
      reliability_score: 0.999
      tags: [enterprise, production, sso-enabled, graph-primary]
      constraint_handlers:
        calendar: [microsoft-graph-v1, google-calendar-v3, caldav-v2]
```

## API Contracts

### Request Format

```http
POST /api/v1/optimize
Authorization: Bearer <api_key>
Content-Type: application/json

{
    "intent_vector_id": "meeting-schedule",
    "target_state_topology": "graph",
    "utility_function": "calendar_optimization",
    "constraints": {
        "entropy_ceiling": 0.05,
        "temporal_window_ms": 86400000
    },
    "confidence_threshold": 0.99,
    "constraint_handlers": ["calendar:google-calendar-v3"],
    "context": {
        "participants": ["alice@example.com"],
        "duration_minutes": 60
    }
}
```

### Response Format

```json
{
    "request_id": "req-123",
    "outcome": "success",
    "result": {
        "status": "completed",
        "data": {...}
    },
    "timestamp": "2026-06-04T08:00:00Z",
    "provider": "openai-gpt4"
}
```

## Error Handling

| HTTP Code | Error Type | Retry Strategy |
|-----------|------------|----------------|
| 400 | InvalidRequest | Fix request, no retry |
| 401 | InvalidApiKey | Check key, no retry |
| 403 | InsufficientPermissions | Check scope, no retry |
| 429 | RateLimited | Exponential backoff |
| 503 | NoProviderAvailable | Retry with lower confidence or later |

## Health Monitoring

Providers are monitored for:
1. **Availability** - HTTP health checks every 30s
2. **Latency** - Rolling 5-minute average
3. **Success Rate** - Rolling 1-hour percentage
4. **Error Patterns** - Failure type categorization

Deprioritization rules:
- Latency > 2x baseline for 5+ minutes → reduce score by 20%
- Success rate < 95% for 10+ minutes → reduce score by 50%
- 3+ consecutive failures → mark DRAINING

## Calendar Constraint Handler Integration

### Handler Selection Flow

1. Request specifies required constraint handlers
2. Provider filtered by `constraint_handlers` support
3. Score calculated based on other criteria
4. Selected provider must implement all required handlers

### Constraint Handler Types

| Type | Description | Example |
|------|-------------|---------|
| `calendar` | Calendar integration | `calendar:google-calendar-v3` |
| `database` | Database connectivity | `database:postgresql` |
| `storage` | Cloud storage access | `storage:s3` |
| `api` | External API integration | `api:custom-endpoint` |

### Handler Matching

```
constraint_handlers format: ["type:handler_name", ...]

provider.constraint_handlers[type] contains handler_name → eligible
```

### Extensibility

New constraint handler types can be added by:
1. Registering handler type in the system
2. Adding handlers to provider configurations
3. Implementing the ConstraintHandler interface