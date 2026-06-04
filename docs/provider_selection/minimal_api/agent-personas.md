# Agent Personas for Provider Selection

## Overview

This document describes the types of agent persons that interact with the provider selection system, using meeting scheduling as the primary use case with `graph` topology (calendar relationships).

## Agent Personas

### 1. Scheduler Agent (Primary)

**Role:** Schedules meetings with 2 persons

**Capabilities:**
- Uses OpenAI GPT-4 for natural language understanding
- Requires low latency (<100ms) for responsive scheduling
- Needs high reliability (99.5%+) for calendar operations

**Example Request:**
```json
{
    "intent": "schedule",
    "goal": "Schedule a meeting with Alice and Bob",
    "context": {
        "participants": ["alice@example.com", "bob@example.com"],
        "duration_minutes": 60,
        "preferred_times": ["2026-06-05T10:00:00Z", "2026-06-05T14:00:00Z"]
    },
    "schema_version": "v1",
    "confidence_threshold": 0.99
}
```

**Provider Match:**
- Intent: `schedule` → matches OpenAI's "solve" capability
- Topology: `graph` (calendar relationships) → supported
- Confidence: 0.99 → meets OpenAI's 0.99 threshold
- **Selected Provider:** OpenAI GPT-4

### 2. Enterprise Scheduler Agent

**Role:** Corporate meeting scheduling with compliance

**Capabilities:**
- Must use enterprise-approved providers
- Requires audit trail
- Needs SSO integration

**Example Request:**
```json
{
    "intent": "schedule",
    "goal": "Schedule quarterly review with executive team",
    "context": {
        "participants": ["exec1@company.com", "exec2@company.com"],
        "duration_minutes": 90,
        "compliance_required": true
    },
    "schema_version": "v1",
    "confidence_threshold": 0.999
}
```

**Provider Match:**
- Intent: `schedule` → matches Azure's "analyze" capability
- Topology: `graph` (enterprise calendar graph) → supported
- Confidence: 0.999 → meets Azure's 0.999 threshold
- **Selected Provider:** Azure OpenAI

### 3. Personal Assistant Agent

**Role:** Personal scheduling for individuals

**Capabilities:**
- Fast response needed
- Simple intent matching
- Lower confidence threshold acceptable

**Example Request:**
```json
{
    "intent": "decide",
    "goal": "Find best time for coffee with Sarah",
    "context": {
        "participants": ["sarah@example.com"],
        "duration_minutes": 30
    },
    "schema_version": "v1",
    "confidence_threshold": 0.8
}
```

**Provider Match:**
- Intent: `decide` → matches OpenAI's "decide" capability
- Topology: `graph` (personal calendar graph) → supported
- Latency: Prefers <50ms
- **Selected Provider:** OpenAI GPT-4

## Provider Selection for Humans

### How Providers Are Chosen

1. **Intent Match** - Does the provider handle this type of request?
2. **Topology Support** - Can it work with graph-based calendars?
3. **Confidence Requirement** - Does it meet the reliability threshold?
4. **Speed Preference** - Is it fast enough for this use case?

### What Agents See

```python
# Agent receives the provider's result
{
    "request_id": "meet-abc-123",
    "outcome": "success",
    "result": {
        "proposed_times": ["2026-06-05T10:00:00Z", "2026-06-05T15:00:00Z"],
        "calendar_ids": ["cal-123", "cal-456"]
    },
    "timestamp": "2026-06-04T08:00:00Z"
}
```

The agent doesn't see which provider was selected - only the final scheduling result.