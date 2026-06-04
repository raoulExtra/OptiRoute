# Authentication Specification

## API Key Management

### Key Issuance
Keys are auto-generated per IP on first API call:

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

### Key Properties

| Attribute | Value |
|-----------|-------|
| Format | `sk-opt-_[a-zA-Z0-9]{32}` |
| Scope | Full optimization access |
| Rate Limits | 100 req/min, 10,000 req/day |
| Storage | SHA-256 hashed, encrypted at rest |

### Authentication Header

```http
Authorization: Bearer sk-opt-abc123def456ghi789jkl012mno345pqr
```

## Key Versions

### v1 - Basic API Key (Active)
- Format: `sk-opt-_[a-zA-Z0-9]{32}`
- Full optimization access

### v2 - Scoped API Key (Planned)
- Format: `sk2-opt-_[a-zA-Z0-9]{32}`
- Per-intent or per-topology access

## Error Codes

| Code | Meaning |
|------|---------|
| 401 | Missing or invalid API key |
| 403 | Key lacks permission |
| 429 | Rate limit exceeded |