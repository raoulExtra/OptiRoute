"""Test minimal API v1"""

import json
import sys
import os
sys.path.insert(0, '/home/peter/sync/project_002/src/py')
from api import handle_request

def test_minimal_valid():
    """Test valid minimal request"""
    body = json.dumps({
        "intent": "solve",
        "goal": "Find path",
        "context": {},
        "schema_version": "v1"
    })
    response, status = handle_request(body)
    assert status == 200
    assert "request_id" in response
    assert response["outcome"] == "success"
    assert "result_location" in response["result"]
    print("PASS: test_minimal_valid")

def test_missing_intent():
    """Test missing intent"""
    body = json.dumps({
        "goal": "Test",
        "context": {},
        "schema_version": "v1"
    })
    response, status = handle_request(body)
    assert status == 400
    assert "intent" in response["error"]
    print("PASS: test_missing_intent")

def test_invalid_context():
    """Test invalid context type"""
    body = json.dumps({
        "intent": "solve",
        "goal": "Test",
        "context": "invalid",
        "schema_version": "v1"
    })
    response, status = handle_request(body)
    assert status == 400
    print("PASS: test_invalid_context")

if __name__ == "__main__":
    test_minimal_valid()
    test_missing_intent()
    test_invalid_context()
    print("\nAll tests passed!")