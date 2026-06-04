# Provider Selection Algorithm Specification

## Decision Process

### Step 1: Parse Request
Extract from incoming request:
- `intent_vector_id` → classify intent (solve/optimize/decide)
- `target_state_topology` → topology requirement (graph/quantum/hybrid)
- `confidence_threshold` → reliability requirement
- `constraints` → optimization bounds

### Step 2: Filter Eligible Providers
Apply eligibility filters in order:

```
FOR each provider WHERE status == ONLINE:
    IF topology NOT IN provider.supported_topologies:
        SKIP
    IF confidence_threshold > provider.min_confidence_threshold:
        SKIP
    IF constraints.entropy_ceiling > provider.max_entropy_ceiling:
        SKIP
    FOR each handler_type, handlers in request.constraint_handlers:
        IF handler NOT IN provider.constraint_handlers[handler_type]:
            SKIP
    ADD to eligible set
```

### Step 3: Rank Providers
Calculate score for each eligible provider:

```
score = w_intent * s_intent + w_topo * s_topo + w_conf * s_conf + w_lat * s_lat

Where weights:
- w_intent = 0.4
- w_topo = 0.3
- w_conf = 0.2
- w_lat = 0.1
```

**Note:** Calendar constraint handler is a binary filter (Step 2), not a scoring factor.

#### Intent Score (s_intent)
- 1.0: exact intent match (e.g., "solve" → provider supports "solve")
- 0.5: partial match (e.g., "optimize" → provider supports "solve")
- 0.0: no match

#### Topology Score (s_topo)
- 1.0: primary topology (graph for calendar use cases)
- 0.7: secondary topology
- 0.3: tertiary topology

#### Confidence Score (s_conf)
```
s_conf = provider.min_confidence_threshold - confidence_threshold
# Higher provider threshold = higher score
```

#### Latency Score (s_lat)
```
s_lat = 1.0 - (provider.latency_ms / 1000.0)
# Lower latency = higher score
```

### Step 4: Select Top Provider
- Sort by score descending
- Select highest scoring provider
- If score < 0.5, return NoProviderAvailable

## Selection Examples

### Example 1: Standard Meeting Schedule
```
Request:
  intent: "solve"
  topology: "graph"
  confidence: 0.99

OpenAI:  intent=1.0, topo=1.0, conf=0.005, lat=0.95 → score=0.955
Azure:   intent=1.0, topo=1.0, conf=0.009, lat=0.90 → score=0.909
Result: OpenAI selected
```

### Example 2: Enterprise Schedule
```
Request:
  intent: "analyze"
  topology: "graph"
  confidence: 0.999

OpenAI:  intent=0.5 (partial), topo=1.0, conf=-0.005, lat=0.95 → score=0.595
Azure:   intent=1.0, topo=1.0, conf=0.009, lat=0.90 → score=0.939
Result: Azure selected
```

### Example 3: Low Confidence Request
```
Request:
  intent: "decide"
  topology: "graph"
  confidence: 0.8

OpenAI:  intent=1.0, topo=1.0, conf=0.19, lat=0.95 → score=0.785
Azure:   intent=1.0, topo=1.0, conf=0.199, lat=0.90 → score=0.779
Result: OpenAI selected (meets confidence, faster)
```

## Provider Failover

If top provider fails:
1. Retry with next highest scoring eligible provider
2. Max 3 retries
3. Return 503 if all fail