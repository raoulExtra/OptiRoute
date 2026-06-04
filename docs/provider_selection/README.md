# Provider Selection Module

Perfect provider selection for the Optimization API.

## Overview

This module provides intelligent provider selection based on request characteristics and provider capabilities.

## Components

### Provider Model (`providers.py`)
- `ProviderStatus` - Enum for provider states (ONLINE, OFFLINE, DEGRADED, MAINTENANCE)
- `ProviderCapability` - Describes what a provider can handle
- `Provider` - Represents a single provider instance
- `ProviderRegistry` - Registry for managing providers

### Selection Logic (`selector.py`)
- `SelectionCriteria` - Criteria for provider matching
- `ProviderConfig` - Configuration for selection behavior
- `ProviderSelector` - Main selector class with scoring logic

## Usage

```python
from provider_selection import ProviderSelector, ProviderRegistry, Provider, ProviderCapability

# Create registry
registry = ProviderRegistry()

# Register providers
capability = ProviderCapability(
    name="optimization-engine-v1",
    description="High-performance optimizer",
    supported_intents=["solve", "optimize"],
    supported_topologies=["graph", "quantum"],
    max_entropy_ceiling=0.1,
    min_confidence_threshold=0.99,
    latency_ms=50,
    reliability_score=0.995,
)
provider = Provider(
    id="opt-1",
    name="Optimizer Alpha",
    endpoint="https://api.example.com",
    status=ProviderStatus.ONLINE,
    capability=capability,
)
registry.register(provider)

# Select provider
selector = ProviderSelector(registry)
result = selector.select_best(
    intent_vector_id="vec-123",
    target_state_topology="graph",
    utility_function="optimize",
    constraints={"entropy_ceiling": 0.04},
    confidence_threshold=0.99,
)
```

## Selection Scoring

Providers are scored based on:
1. **Reliability** (up to 40 points)
2. **Latency** (up to 30 points)
3. **Throughput** (up to 20 points)
4. **Agent preference** (up to 25 points)
5. **Utility function match** (up to 15 points)
6. **Confidence threshold** (up to 20 points)

## Testing

Run tests with:
```bash
cd src/py && PYTHONPATH=./ python3 -m pytest tests/unit/provider_selection/ -v
```

## Minimal API Integration

See [minimal_api/INTEGRATION.md](minimal_api/INTEGRATION.md) for integration with the Optimization API.

## Human Information

See [minimal_api/HUMAN.md](minimal_api/HUMAN.md) for user-facing documentation.