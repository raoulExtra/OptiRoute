"""
Minimal API v1 implementation for Story 1
"""

import json
import uuid
from datetime import datetime

def handle_request(body):
    """Handle minimal API request"""
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON"}, 400
    
    # Validate required fields
    required = ["intent", "goal", "context", "schema_version"]
    for field in required:
        if field not in data:
            return {"error": f"{field} is required"}, 400
    
    # Validate intent
    if data["intent"] not in ["solve", "optimize", "decide"]:
        return {"error": "invalid intent"}, 400
    
    # Validate context is object
    if not isinstance(data["context"], dict):
        return {"error": "context must be an object"}, 400
    
    # Process and respond
    request_id = str(uuid.uuid4())
    return {
        "request_id": request_id,
        "outcome": "success",
        "result": {
            "status": "completed",
            "result_location": f"/api/v1/results/{request_id}"
        },
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }, 200

if __name__ == "__main__":
    # Test minimal request
    test_input = json.dumps({
        "intent": "solve",
        "goal": "Find the best path",
        "context": {},
        "schema_version": "v1"
    })
    response, status = handle_request(test_input)
    print(json.dumps(response, indent=2))