# OPR Integration Specification

This document defines the technical specification for integrating with the Open Policy Repository (OPR). Any implementation that follows this specification will be compatible with the OPR ecosystem.

## API Endpoints

### 1. Policy Resolution by Hash

**Endpoint**: `GET /hashes/{hash64}`

**Description**: Retrieves a policy by its canonical SHA-256 hash (64-character hex string).

**Response**:
```json
{
  "id": "string",
  "language": "string",
  "text": "string",
  "hash": "string (64 hex chars)",
  "resolved_from": "URL string",
  "valid": "boolean"
}
```

**Status Codes**:
- `200`: Policy found and validated
- `404`: Policy with specified hash not found
- `500`: Server error

### 2. Policy Resolution by ID and Language

**Endpoint**: `GET /policies/{id}/{lang}.yaml`

**Description**: Retrieves a policy by its ID and language code.

**Response**: Returns the policy YAML content directly.

**Status Codes**:
- `200`: Policy found
- `404`: Policy with specified ID and language not found
- `500`: Server error

### 3. Batch Policy Resolution

**Endpoint**: `POST /policies/batch`

**Description**: Retrieves multiple policies in a single request.

**Request Body**:
```json
{
  "requests": [
    {
      "type": "by_hash|by_id_lang",
      "identifier": "hash_value|policy_id",
      "language": "optional, for by_id_lang"
    }
  ]
}
```

**Response**:
```json
{
  "responses": [
    {
      "status": "success|not_found|error",
      "policy": { ... },
      "error": "optional error message"
    }
  ]
}
```

## Client Requirements

### 1. Hash Verification

All clients MUST verify the SHA-256 hash of any policy received:

1. Calculate SHA-256 of the policy text
2. Compare with the provided hash
3. Reject if hashes don't match

### 2. Size Validation

All clients MUST validate that policy text does not exceed 8192 bytes.

### 3. Schema Validation

All clients SHOULD validate that policy content matches the official schema.

### 4. Timeout Handling

All clients SHOULD implement reasonable timeouts (recommended: 30 seconds) for policy resolution requests.

### 5. Retry Logic

All clients SHOULD implement exponential backoff for failed requests:
- Initial delay: 1 second
- Maximum retries: 3
- Multiplier: 2 (1s, 2s, 4s)

## Security Requirements

### 1. Transport Security

All communication with OPR endpoints MUST use HTTPS (TLS 1.2 or higher).

### 2. Certificate Validation

Clients MUST validate server certificates against trusted CA roots.

### 3. Policy Isolation

Resolved policies MUST be processed in isolated environments to prevent code execution or other security risks.

## Caching Requirements

### 1. Local Caching

Clients SHOULD cache resolved policies locally to reduce network requests and improve performance.

### 2. Cache Validation

Cached policies SHOULD be validated against their hashes periodically (e.g., when the application restarts).

### 3. Cache Size Limits

Client implementations SHOULD limit cache size to prevent resource exhaustion (recommended: 100MB).

## Error Handling

### 1. Network Errors

- Implement retry logic with exponential backoff
- Provide clear error messages to users
- Fall back to cached policies when possible

### 2. Validation Errors

- Reject policies with invalid hashes
- Reject policies that exceed size limits
- Reject policies that don't match the schema

### 3. Policy Application Errors

- Log policy application failures
- Provide fallback behavior when policies can't be applied
- Alert users when critical policies can't be loaded

## Performance Requirements

### 1. Response Time

- Policy resolution should complete within 5 seconds under normal conditions
- Clients should implement asynchronous loading where possible

### 2. Resource Usage

- Memory usage should be proportional to the number of cached policies
- CPU usage should be minimal during hash verification and validation

## Testing Requirements

### 1. Conformance Tests

All implementations MUST pass the official OPR conformance tests located at `integrations/tests/conformance.yaml`.

### 2. Compatibility Tests

All implementations SHOULD be tested against policies from the official registry.

### 3. Security Tests

All implementations SHOULD be tested for common security vulnerabilities.

## Versioning

### 1. API Versioning

The OPR API uses semantic versioning. Breaking changes will increment the major version number.

### 2. Schema Versioning

Policy schemas are versioned separately. New versions maintain backward compatibility for at least 12 months.

## Extensions

### 1. Custom Endpoints

Implementations MAY support custom endpoints, but MUST support the standard endpoints defined above.

### 2. Additional Features

Implementations MAY include additional features, but MUST not break compatibility with the core specification.

## Compliance

Implementations that fully comply with this specification may use the "OPR Compatible" badge:

```markdown
[![OPR Compatible](https://img.shields.io/badge/OPR-Compatible-brightgreen)](https://github.com/opr/spec)
```

To verify compliance, run the official test suite:

```bash
npm run test:compliance
```

## Examples

### JavaScript Implementation

```javascript
class OPRClient {
  constructor(baseURL) {
    this.baseURL = baseURL;
  }
  
  async resolvePolicyByHash(hash) {
    // Validate hash format
    if (!/^[a-f0-9]{64}$/.test(hash)) {
      throw new Error('Invalid hash format');
    }
    
    const response = await fetch(`${this.baseURL}/hashes/${hash}`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    
    const policy = await response.json();
    
    // Verify hash
    const computedHash = await this.computeHash(policy.text);
    if (computedHash !== policy.hash) {
      throw new Error('Hash verification failed');
    }
    
    // Validate size
    if (new Blob([policy.text]).size > 8192) {
      throw new Error('Policy exceeds size limit');
    }
    
    return policy;
  }
  
  async computeHash(text) {
    const encoder = new TextEncoder();
    const data = encoder.encode(text.trim());
    const hashBuffer = await crypto.subtle.digest('SHA-256', data);
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    return hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
  }
}
```

### Python Implementation

```python
import hashlib
import requests
from typing import Dict, Any

class OPRClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
    
    def resolve_policy_by_hash(self, hash_val: str) -> Dict[str, Any]:
        # Validate hash format
        if not isinstance(hash_val, str) or len(hash_val) != 64 or not all(c in '0123456789abcdef' for c in hash_val):
            raise ValueError('Invalid hash format')
        
        response = requests.get(f"{self.base_url}/hashes/{hash_val}", timeout=30)
        response.raise_for_status()
        
        policy = response.json()
        
        # Verify hash
        computed_hash = self.compute_hash(policy['text'])
        if computed_hash != policy['hash']:
            raise ValueError('Hash verification failed')
        
        # Validate size
        if len(policy['text'].encode('utf-8')) > 8192:
            raise ValueError('Policy exceeds size limit')
        
        return policy
    
    def compute_hash(self, text: str) -> str:
        return hashlib.sha256(text.strip().encode('utf-8')).hexdigest()
```

## Support

For questions about this specification, please open an issue in the repository or contact the maintainers.

## License

This specification is licensed under the Apache License 2.0.
