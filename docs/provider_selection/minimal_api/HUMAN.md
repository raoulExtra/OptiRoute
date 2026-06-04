# Provider Selection for Humans

## What is Provider Selection?

Provider selection is how the API chooses the best "computational engine" to handle your optimization request. Think of it like choosing the right expert for a job.

## Why It Matters

When you submit an optimization request, the system automatically picks the most suitable provider based on:
- **Your request type** (solve, optimize, decide)
- **Confidence requirements** (how certain you need the answer)
- **Performance needs** (speed and reliability)

## For Human Users

### What You Don't Need to Worry About

- **Provider details** - The system handles selection automatically
- **Technical configuration** - Your API client manages this
- **Load balancing** - Multiple providers are handled transparently

### What You Should Know

1. **Request ID** - Every request gets a unique ID for tracking
2. **Audit trail** - All decisions are logged for review
3. **Error handling** - If no provider is available, you'll get a clear error
4. **API Key** - Automatically generated per IP (see [key-version.md](key-version.md))

## For Agent Developers

### Integration Points

```python
# Your code sends the request
response = api.call({
    "intent": "optimize",
    "goal": "Find best configuration",
    "context": {...},
    "schema_version": "v1",
    "confidence_threshold": 0.99  # System will find a provider meeting this
})

# The provider selection happens behind the scenes
# You'll get the best result without needing to choose providers
```

### Provider Selection Flow

```
Your Request
    ↓
API validates request
    ↓
System extracts criteria (intent, topology, confidence)
    ↓
Selector finds best matching providers
    ↓
Request routed to top-ranked provider
    ↓
Response returned with metadata
```

### Error Scenarios

| Error Code | Meaning | What to Do |
|------------|---------|------------|
| 400 | Invalid request | Check your request format |
| 503 | No provider available | Retry later or lower confidence threshold |
| 429 | Rate limited | Wait and retry with backoff |

## For Operators/SREs

### Monitoring Provider Health

Providers are monitored for:
- **Availability** (online/offline status)
- **Response time** (latency metrics)
- **Success rate** (reliability scores)
- **Error patterns** (failure analysis)

### Common Issues

1. **Provider Offline** - System automatically routes to backup
2. **High Latency** - Selector prioritizes faster providers
3. **Low Reliability** - Provider temporarily deprioritized

### Audit Trail

Every provider selection is logged with:
- Selected provider ID
- Selection score
- Reasoning (why this provider was chosen)
- Request hash for deduplication

## Recommended Providers

### OpenAI GPT-4
- **Best for:** General optimization tasks
- **Reliability:** 99.5%+
- **Speed:** <100ms typical
- **When to use:** Standard optimization requests

### Azure OpenAI
- **Best for:** Enterprise workloads
- **Reliability:** 99.9%+
- **Speed:** <200ms typical
- **When to use:** Mission-critical applications

## Human-Friendly Selection Criteria

| Your Need | System Does This |
|-----------|------------------|
| Fast answer | Picks low-latency providers |
| High confidence | Picks providers with high reliability |
| Complex task | Matches intent to provider capabilities |
| Enterprise use | Prioritizes Azure-backed providers |

## Questions?

- **Why did my request fail?** Check the error code and retry
- **Can I choose my provider?** No, but the system picks the best one
- **Is my data safe?** Yes, providers follow strict security protocols