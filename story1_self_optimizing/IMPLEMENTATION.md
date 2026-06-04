# Implementation Guide for Story 1

## Step 1: Request Validation
```python
def validate_request(data):
    required = ['intent', 'goal', 'context', 'schema_version']
    for field in required:
        if field not in data:
            return False, f"{field} is required"
    
    if not isinstance(data['context'], dict):
        return False, "context must be an object"
    
    if len(data.get('constraints', [])) > 32:
        return False, "constraints max 32 items"
    
    return True, None
```

## Step 2: Process Goal
```python
def process_goal(request):
    # Generate request_id
    request_id = str(uuid.uuid4())
    
    # Log to audit
    audit_log(request_id, request)
    
    # Process (mock)
    result = {
        "request_id": request_id,
        "outcome": "success",
        "result": {"confidence": 0.85, "data": {}},
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    # Log response
    audit_log_response(request_id, result)
    
    return result
```

## Step 3: Audit Trail
```python
def audit_log(request_id, request):
    record = {
        "request_id": request_id,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "caller_id": get_caller_id(),
        "schema_version": request.get('schema_version'),
        "policy_version": "v1",
        "input_hash": hashlib.sha256(json.dumps(request).encode()).hexdigest(),
        "outcome": "pending"
    }
    # Store in append-only log
```