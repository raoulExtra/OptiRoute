# Provider Selection Test Specification

## Test Categories

### 1. Unit Tests

#### Eligibility Filtering
- Test: Provider excluded when topology unsupported
- Test: Provider excluded when confidence threshold not met
- Test: Provider excluded when entropy ceiling exceeded
- Test: Provider included when all criteria pass
- Test: OFFLINE provider always excluded

#### Scoring Calculation
- Test: Intent score exact match = 1.0
- Test: Intent score partial match = 0.5
- Test: Intent score no match = 0.0
- Test: Topology score primary = 1.0, secondary = 0.7, tertiary = 0.3
- Test: Latency score calculation bounds (0.0-1.0)
- Test: Confidence margin calculation

#### Selection Logic
- Test: Returns highest scoring provider
- Test: Returns 503 when no eligible providers
- Test: Failover to next provider on failure
- Test: Max 3 retries before 503

#### Calendar Constraint Handler
- Test: Provider excluded when handler not supported
- Test: Provider eligible when handler matches
- Test: Multiple handlers supported by single provider

### 2. Integration Tests

#### End-to-End Flow
```
POST /api/v1/optimize
→ Provider selected
→ Request forwarded
→ Response returned
```

#### Provider Health Integration
- Test: OFFLINE provider not selected
- Test: Degraded provider score reduction
- Test: Automatic recovery after health check passes

### 3. Load Tests

#### Concurrent Selection
- 100 concurrent requests with same criteria
- Verify consistent provider selection
- Verify no race conditions in scoring

#### Failover Under Load
- Primary provider fails
- 100 requests routed to backup
- Verify 100% success rate

## Test Cases

| ID | Scenario | Expected |
|----|----------|----------|
| TC-001 | Single eligible provider | Select that provider |
| TC-002 | Multiple eligible providers | Select highest score |
| TC-003 | No eligible providers | Return 503 |
| TC-004 | Top provider fails, backup available | Failover to backup |
| TC-005 | All providers fail | Return 503 |
| TC-006 | Request with entropy=0.05, provider max=0.1 | Provider eligible |
| TC-007 | Request with entropy=0.15, provider max=0.1 | Provider excluded |
| TC-008 | Confidence 0.99, provider min=0.99 | Provider eligible |
| TC-009 | Confidence 0.999, provider min=0.99 | Provider excluded |
| TC-010 | Graph topology, provider supports graph | Topology score = 1.0 |
| TC-011 | Quantum topology, provider supports graph | Provider excluded |
| TC-012 | Constraint handler = calendar:google-calendar-v3, provider supports it | Provider eligible |
| TC-013 | Constraint handler = calendar:google-calendar-v3, provider doesn't support it | Provider excluded |
| TC-014 | Constraint handler = database:postgresql, provider supports it | Provider eligible |
| TC-015 | Multiple constraint handlers, all supported | Provider eligible |
| TC-016 | Multiple constraint handlers, one not supported | Provider excluded |

## Mock Provider Configuration

```yaml
test_providers:
  fast-provider:
    id: fast-provider
    latency_ms: 50
    min_confidence_threshold: 0.99
    supported_topologies: [graph]
    supported_intents: [solve]
    constraint_handlers:
      calendar: [google-calendar-v3, microsoft-graph-v1]

  slow-provider:
    id: slow-provider
    latency_ms: 500
    min_confidence_threshold: 0.999
    supported_topologies: [graph, quantum]
    supported_intents: [solve, optimize]
    constraint_handlers:
      calendar: [microsoft-graph-v1]
```

## Test Fixtures

### SelectionCriteria fixtures
```python
FIXTURE_BASIC = SelectionCriteria(
    intent_vector_id="solve",
    target_state_topology="graph",
    utility_function="calendar_optimization",
    constraints={"entropy_ceiling": 0.05},
    confidence_threshold=0.99,
    constraint_handlers=["calendar:google-calendar-v3"]
)

FIXTURE_ENTERPRISE = SelectionCriteria(
    intent_vector_id="analyze",
    target_state_topology="graph",
    utility_function="compliance_optimization",
    constraints={"entropy_ceiling": 0.01, "temporal_window_ms": 3600000},
    confidence_threshold=0.999,
    constraint_handlers=["calendar:microsoft-graph-v1"]
)

FIXTURE_DATABASE = SelectionCriteria(
    intent_vector_id="optimize",
    target_state_topology="hybrid",
    utility_function="query_optimization",
    constraints={"max_latency_ms": 100},
    confidence_threshold=0.95,
    constraint_handlers=["database:postgresql"]
)
```