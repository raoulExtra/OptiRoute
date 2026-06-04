# Minimal Radical Agent API

A systematic requirements set for a minimal, practical API useful for today's agents while supporting future radical upgrades.

## Project Structure

```
project_002/
├── README.md              # This file
├── docs/                  # Documentation
│   ├── requirements_collection_plan.md
│   ├── user_stories_and_use_cases.md
│   └── minimal_api_*.md
├── spec/                  # API Specifications
│   ├── minimal_api_first_draft.yaml
│   └── openapi_optimization_api.yaml
├── tests/                 # Test Artifacts
│   ├── validation/
│   ├── responses/
│   ├── audit/
│   ├── integration/
│   └── *.json
└── human_aspects/         # (legacy, contents moved to docs/)
```

## Quick Start

1. **Read the requirements**: `docs/requirements_collection_plan.md`
2. **Review user stories**: `docs/user_stories_and_use_cases.md`
3. **Check test artifacts**: `tests/README.md`
4. **Review API spec**: `spec/openapi_optimization_api.yaml`

## Test Execution

```bash
cd tests
# Run validation tests
python3 -c "import json; json.load(open('validation/request_validation_cases.json'))"
```

## Status

- ✅ Requirements collection complete
- ✅ 97+ test cases defined
- ✅ User stories for human and autonomous agents
- ✅ API specifications drafted