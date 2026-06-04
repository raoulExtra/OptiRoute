from typing import Optional
from models import (
    Provider,
    ProviderStatus,
    ProviderCapability,
    SelectionCriteria,
    ProviderMatchResult,
)


class ProviderSelectionEngine:
    def __init__(self, providers: list[Provider]):
        self.providers = providers

    def select(self, criteria: SelectionCriteria) -> Optional[ProviderMatchResult]:
        eligible = [p for p in self.providers if self._is_eligible(p, criteria)]
        if not eligible:
            return None
        
        scored = [(p, self._calculate_score(p, criteria)) for p in eligible]
        scored.sort(key=lambda x: x[1], reverse=True)
        
        best_provider, best_score = scored[0]
        if best_score < 0.5:
            return None
        
        return ProviderMatchResult(
            provider_id=best_provider.id,
            score=best_score,
            reason=self._generate_reason(best_provider, criteria)
        )

    def _is_eligible(self, provider: Provider, criteria: SelectionCriteria) -> bool:
        if provider.status != ProviderStatus.ONLINE:
            return False
        
        if criteria.target_state_topology not in provider.capability.supported_topologies:
            return False
        
        if criteria.confidence_threshold > provider.capability.min_confidence_threshold:
            return False
        
        entropy_ceiling = criteria.constraints.get("entropy_ceiling", 0)
        if entropy_ceiling > provider.capability.max_entropy_ceiling:
            return False
        
        for handler in criteria.constraint_handlers:
            handler_type, handler_name = self._parse_handler(handler)
            if handler_type not in provider.capability.constraint_handlers:
                return False
            if handler_name not in provider.capability.constraint_handlers[handler_type]:
                return False
        
        return True

    def _parse_handler(self, handler: str) -> tuple[str, str]:
        parts = handler.split(":", 1)
        if len(parts) == 2:
            return parts[0], parts[1]
        return handler, handler

    def _calculate_score(self, provider: Provider, criteria: SelectionCriteria) -> float:
        intent_score = self._calculate_intent_score(provider, criteria)
        topology_score = self._calculate_topology_score(provider, criteria)
        confidence_margin = provider.capability.min_confidence_threshold - criteria.confidence_threshold
        latency_score = 1.0 - (provider.capability.latency_ms / 1000.0)
        
        score = (
            0.4 * intent_score +
            0.3 * topology_score +
            0.2 * max(0, confidence_margin) +
            0.1 * max(0, latency_score)
        )
        return min(1.0, max(0.0, score))

    def _calculate_intent_score(self, provider: Provider, criteria: SelectionCriteria) -> float:
        if criteria.utility_function in provider.capability.supported_intents:
            return 1.0
        if criteria.intent_vector_id in provider.capability.supported_intents:
            return 0.5
        return 0.0

    def _calculate_topology_score(self, provider: Provider, criteria: SelectionCriteria) -> float:
        if criteria.target_state_topology in provider.capability.supported_topologies:
            idx = provider.capability.supported_topologies.index(criteria.target_state_topology)
            return 1.0 - (idx * 0.15)
        return 0.0

    def _generate_reason(self, provider: Provider, criteria: SelectionCriteria) -> str:
        reasons = []
        if criteria.utility_function in provider.capability.supported_intents:
            reasons.append(f"intent match: {criteria.utility_function}")
        reasons.append(f"topology: {criteria.target_state_topology}")
        reasons.append(f"confidence: {criteria.confidence_threshold}")
        return ", ".join(reasons)