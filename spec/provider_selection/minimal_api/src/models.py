from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from enum import Enum


class ProviderStatus(Enum):
    ONLINE = "online"
    OFFLINE = "offline"
    DRAINING = "draining"


@dataclass
class SelectionCriteria:
    intent_vector_id: str
    target_state_topology: str
    utility_function: str
    constraints: Dict[str, Any]
    confidence_threshold: float
    constraint_handlers: List[str] = field(default_factory=list)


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
    constraint_handlers: Dict[str, List[str]]


@dataclass
class Provider:
    id: str
    name: str
    endpoint: str
    status: ProviderStatus
    capability: ProviderCapability


@dataclass
class ProviderMatchResult:
    provider_id: str
    score: float
    reason: str