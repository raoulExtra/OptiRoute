# API Key Authentication

## Overview

API keys are automatically issued to agents for API access. Each IP address receives exactly one key.

## Key Issuance

### Automatic Key Generation
Keys are generated automatically when an agent first calls the API:

```http
POST /api/v1/auth/request-key
X-Client-IP: 192.168.1.100
```

**Response:**
```json
{
    "api_key": "sk-opt-abc123def456ghi789jkl012mno345pqr",
    "expires_at": "2027-06-04T08:29:05Z",
    "rate_limit": 100
}
```

### One Key Per IP
- Each IP address receives exactly one API key
- Keys cannot be regenerated for the same IP
- Lost keys must be recovered via IP verification

## Key Versions

### v1 - Basic API Key
**Status:** Active (default)

**Format:** `sk-opt-_[a-zA-Z0-9]{32}`

**Scope:** Full optimization access

**Rate Limits:**
- 100 requests/minute per key
- 10,000 requests/day per key

**Example:**
```
sk-opt-abc123def456ghi789jkl012mno345pqr
```

### v2 - Scoped API Key (Planned)
**Status:** Future

**Format:** `sk2-opt-_[a-zA-Z0-9]{32}`

**Scope:** Per-intent or per-topology access

**Example:**
```
sk2-opt-abc123def456ghi789jkl012mno345pqr_scope=solve,optimize
```

## Authentication Flow

```
1. Agent calls /api/v1/auth/request-key (auto-generates key for IP)
2. Agent receives API key
3. Agent includes key in Authorization header
4. API validates key signature and scope
5. Request processed with key's permissions
6. Audit log records key usage
```

## Header Format

```http
Authorization: Bearer sk-opt-abc123def456ghi789jkl012mno345pqr
```

## Error Responses

| Code | Meaning |
|------|---------|
| 401 | Missing or invalid API key |
| 403 | Key lacks permission for this operation |
| 429 | Rate limit exceeded for this key |

## Key Management

### Creating Keys
```bash
# Via API
POST /api/v1/keys
Authorization: Bearer <admin_key>
{
    "name": "my-app-key",
    "scope": ["solve", "optimize", "decide"],
    "rate_limit": 100
}
```

### Rotating Keys
- Keys can be rotated via dashboard or API
- Old keys remain valid for 24 hours during rotation
- Emergency revocation available

### Key Storage
- Keys are stored hashed (SHA-256)
- Never logged in plaintext
- Encrypted at rest