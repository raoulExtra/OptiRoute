import pytest
from models import (
    SelectionCriteria,
    Provider,
    ProviderStatus,
    ProviderCapability,
)
from engine import ProviderSelectionEngine


def create_test_provider(
    id: str,
    latency_ms: int = 50,
    min_confidence: float = 0.99,
    supported_topologies: list = None,
    supported_intents: list = None,
    constraint_handlers: dict = None,
    status: ProviderStatus = ProviderStatus.ONLINE
) -> Provider:
    return Provider(
        id=id,
        name=f"Test Provider {id}",
        endpoint=f"https://api.test/{id}",
        status=status,
        capability=ProviderCapability(
            name=f"Test Engine {id}",
            description="Test provider",
            supported_intents=supported_intents or ["solve", "optimize", "decide"],
            supported_topologies=supported_topologies or ["graph", "hybrid"],
            max_entropy_ceiling=0.1,
            min_confidence_threshold=min_confidence,
            latency_ms=latency_ms,
            throughput_ops=1000,
            reliability_score=0.995,
            tags=["test"],
            constraint_handlers=constraint_handlers or {"calendar": ["google-calendar-v3"]}
        )
    )


class TestEligibilityFiltering:
    def test_provider_excluded_when_topology_unsupported(self):
        provider = create_test_provider(
            id="test-1",
            supported_topologies=["quantum"]
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="calendar_optimization",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None

    def test_provider_excluded_when_confidence_threshold_not_met(self):
        provider = create_test_provider(
            id="test-1",
            min_confidence=0.95
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="calendar_optimization",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None

    def test_provider_excluded_when_entropy_ceiling_exceeded(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={"calendar": ["google-calendar-v3"]}
        )
        provider.capability.max_entropy_ceiling = 0.05
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="calendar_optimization",
            constraints={"entropy_ceiling": 0.1},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None

    def test_offline_provider_always_excluded(self):
        provider = create_test_provider(
            id="test-1",
            status=ProviderStatus.OFFLINE
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="calendar_optimization",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None

    def test_provider_excluded_when_constraint_handler_not_supported(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={"database": ["postgresql"]}
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="calendar_optimization",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None


class TestScoringCalculation:
    def test_intent_score_exact_match(self):
        provider = create_test_provider(id="test-1")
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        score = engine._calculate_score(provider, criteria)
        assert score > 0.5

    def test_topology_score_primary(self):
        provider = create_test_provider(
            id="test-1",
            supported_topologies=["graph", "hybrid"]
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        score = engine._calculate_score(provider, criteria)
        assert score > 0.5


class TestProviderSelection:
    def test_returns_highest_scoring_provider(self):
        fast_provider = create_test_provider(id="fast", latency_ms=50)
        slow_provider = create_test_provider(id="slow", latency_ms=500)
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([slow_provider, fast_provider])
        result = engine.select(criteria)
        assert result.provider_id == "fast"

    def test_returns_503_when_no_eligible_providers(self):
        provider = create_test_provider(
            id="test-1",
            min_confidence=0.95,
            constraint_handlers={"database": ["postgresql"]}
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None


class TestConstraintHandlerSupport:
    def test_provider_eligible_when_handler_supported(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={"calendar": ["google-calendar-v3", "microsoft-graph-v1"]}
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is not None
        assert result.provider_id == "test-1"

    def test_provider_excluded_when_handler_not_supported(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={"database": ["postgresql"]}
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=["calendar:google-calendar-v3"]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None

    def test_multiple_constraint_handlers_all_required(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={
                "calendar": ["google-calendar-v3"],
                "database": ["postgresql"]
            }
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=[
                "calendar:google-calendar-v3",
                "database:postgresql"
            ]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is not None

    def test_multiple_constraint_handlers_one_missing(self):
        provider = create_test_provider(
            id="test-1",
            constraint_handlers={
                "calendar": ["google-calendar-v3"],
                "database": ["mysql"]
            }
        )
        criteria = SelectionCriteria(
            intent_vector_id="solve",
            target_state_topology="graph",
            utility_function="solve",
            constraints={"entropy_ceiling": 0.05},
            confidence_threshold=0.99,
            constraint_handlers=[
                "calendar:google-calendar-v3",
                "database:postgresql"
            ]
        )
        engine = ProviderSelectionEngine([provider])
        result = engine.select(criteria)
        assert result is None