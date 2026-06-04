# Provider Selection for Minimal API

## Integration with Optimization API

The provider selection module integrates with the Optimization API to route requests to the most appropriate provider.

## Request Flow

1. **Incoming Request** → API receives optimization request
2. **Parse Criteria** → Extract intent, topology, constraints, confidence
3. **Select Provider** → Selector ranks available providers
4. **Route Request** → Forward to selected provider
5. **Return Result** → Return response to client

## Example Integration

```python
from api import handle_request
from provider_selection import ProviderSelector, ProviderRegistry

registry = ProviderRegistry()
selector = ProviderSelector(registry)

def handle_optimization_request(body):
    data, status = handle_request(body)
    if status != 200:
        return data, status
    
    criteria = SelectionCriteria(
        intent_vector_id=data.get("intent_vector_id", ""),
        target_state_topology=data.get("target_state_topology", ""),
        utility_function=data.get("utility_function", ""),
        constraints=data.get("constraints", {}),
        confidence_threshold=data.get("confidence_threshold", 0.99),
    )
    
    result = selector.select(criteria)
    if not result:
        return {"error": "No suitable provider found"}, 503
    
    # Forward to selected provider
    return forward_to_provider(result.provider, data)
```

## Selection Parameters

| Parameter | Source | Description |
|-----------|--------|-------------|
| `intent_vector_id` | Request body | Stable identifier for the intent vector |
| `target_state_topology` | Request body | **Primary: `graph`** (calendar relationships), quantum, or hybrid topology |
| `utility_function` | Request body | Optimization objective |
| `entropy_ceiling` | Constraints | Maximum allowed entropy |
| `temporal_window_ms` | Constraints | Time window for optimization |
| `confidence_threshold` | Request body | Required confidence level |

## Provider Matching Rules

A provider is eligible if:
- Supports the utility function as intent
- Supports the target topology
- `entropy_ceiling <= provider.max_entropy_ceiling`
- `confidence_threshold <= provider.min_confidence_threshold`
- Provider status is ONLINE

## Recommended Providers

### 1. OpenAI
**Best for:** General optimization with graph-based relationships
- **Reliability:** 0.995+
- **Latency:** ~50-100ms
- **Throughput:** High
- **Confidence threshold:** 0.99+
- **Topology support:** **Graph** (primary), hybrid
- **Tags:** production, optimized

### 2. Azure OpenAI Service
**Best for:** Enterprise-scale optimization with graph topologies
- **Reliability:** 0.999+
- **Latency:** ~100-200ms
- **Throughput:** Very high
- **Confidence threshold:** 0.99+
- **Topology support:** **Graph** (primary), quantum, hybrid
- **Tags:** enterprise, production, sso-enabled

### Default Provider Configuration (Graph Topology Primary)

```python
DEFAULT_PROVIDERS = {
    "openai-gpt4": Provider(
        id="openai-gpt4",
        name="OpenAI GPT-4",
        endpoint="https://api.openai.com/v1/chat/completions",
        status=ProviderStatus.ONLINE,
        capability=ProviderCapability(
            name="Graph Optimization Engine",
            description="High-performance optimization with GPT-4 for graph-based problems",
            supported_intents=["solve", "optimize", "decide"],
            supported_topologies=["graph", "hybrid"],  # Graph is primary
            max_entropy_ceiling=0.1,
            min_confidence_threshold=0.99,
            latency_ms=50,
            throughput_ops=1000,
            reliability_score=0.995,
            tags=["production", "optimized", "graph-primary"],
        ),
    ),
    "azure-openai": Provider(
        id="azure-openai",
        name="Azure OpenAI",
        endpoint="https://your-resource.openai.azure.com/",
        status=ProviderStatus.ONLINE,
        capability=ProviderCapability(
            name="Enterprise Graph Engine",
            description="Enterprise-grade optimization with Azure OpenAI for graph topologies",
            supported_intents=["solve", "optimize", "decide", "analyze"],
            supported_topologies=["graph", "quantum", "hybrid"],  # Graph is primary
            max_entropy_ceiling=0.05,
            min_confidence_threshold=0.999,
            latency_ms=100,
            throughput_ops=5000,
            reliability_score=0.999,
            tags=["enterprise", "production", "sso-enabled", "graph-primary"],
        ),
    ),
}
```

## What the Agent Receives Back

The agent receives the **result from the selected provider**, not the selection itself:

```python
{
    "request_id": "abc-123",
    "outcome": "success",
    "result": {
        "status": "completed",
        "data": { ... }
    },
    "timestamp": "2026-06-04T08:00:00Z",
    "provider": "openai-gpt4"
}
```

The selection happens internally - the agent only sees the final result from the provider that was chosen.

## API Key Authentication

All requests require a valid API key in the `Authorization` header:

```http
Authorization: Bearer sk-opt-abc123def456ghi789jkl012mno345pqr
```

See [key-version.md](key-version.md) for key versions and management.