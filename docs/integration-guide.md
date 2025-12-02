# OPR Integration Guide

## Overview

This guide provides instructions for integrating the Open Policy Repository (OPR) into your systems. The OPR provides a standardized way to validate system behavior against community-curated, cryptographically-verifiable policy statements.

## Integration Approaches

### 1. Client Library Integration

The recommended approach is to use one of the official OPR client libraries:

- **JavaScript/Node.js**: `@opr/client`
- **Python**: `opr`
- **Rust**: `opr`

### 2. Direct API Integration

For systems that cannot use the official libraries, you can integrate directly with the OPR API following the [API Specification](../integrations/spec/).

### 3. Offline Integration

For systems operating without internet access, policies can be pre-loaded and validated against cached hashes.

## JavaScript/Node.js Integration

### Installation

```bash
npm install @opr/client
```

### Basic Usage

```javascript
import { resolvePolicy, validatePolicy } from '@opr/client';

// Resolve a policy by its hash
const policy = await resolvePolicy({
  hash: 'a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2'
});

// Validate the policy
if (validatePolicy(policy)) {
  console.log('Policy is valid and can be applied');
} else {
  console.log('Policy validation failed');
}
```

### Advanced Usage

```javascript
import { PolicyValidator } from '@opr/client';

// Create a validator with multiple policies
const validator = new PolicyValidator([
  'core/privacy',
  'core/safety',
  'domain/healthcare'
]);

// Validate a behavior against policies
const result = await validator.validate({
  action: 'process_patient_data',
  data: { /* ... */ }
});

if (result.compliant) {
  // Allow the action
} else {
 // Block the action with reason
  console.log(result.reason);
}
```

## Python Integration

### Installation

```bash
pip install opr
```

### Basic Usage

```python
from opr import resolve_policy, validate_policy

# Resolve a policy by its hash
policy = resolve_policy(hash="a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2")

# Validate the policy
if validate_policy(policy):
    print("Policy is valid and can be applied")
else:
    print("Policy validation failed")
```

### Advanced Usage

```python
from opr import PolicyValidator

# Create a validator with multiple policies
validator = PolicyValidator([
    "core/privacy",
    "core/safety",
    "domain/healthcare"
])

# Validate a behavior against policies
result = validator.validate({
    "action": "process_patient_data",
    "data": { ... }
})

if result.compliant:
    # Allow the action
    pass
else:
    # Block the action with reason
    print(result.reason)
```

## Rust Integration

### Dependencies

Add to your `Cargo.toml`:

```toml
[dependencies]
opr = "0.1"
```

### Basic Usage

```rust
use opr::{resolve_policy, validate_policy};

// Resolve a policy by its hash
let policy = resolve_policy("a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2").await?;

// Validate the policy
if validate_policy(&policy)? {
    println!("Policy is valid and can be applied");
} else {
    println!("Policy validation failed");
}
```

## API Specification

### Resolving by Hash

```
GET /hashes/{hash64}
```

Returns the policy with the specified hash, if it exists.

### Resolving by ID and Language

```
GET /policies/{id}/{lang}.yaml
```

Returns the policy with the specified ID in the requested language.

### Response Format

```json
{
  "id": "core/privacy",
  "language": "en",
  "text": "Personal data shall only be processed with explicit, informed...",
  "hash": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
  "resolved_from": "https://github.com/bitwelderman/opr/policies/core/privacy/en.yaml",
  "valid": true
}
```

## Security Considerations

### Hash Verification

Always verify the hash of any policy before applying it:

```javascript
// JavaScript example
const computedHash = sha256(policy.text);
if (computedHash !== policy.hash) {
  throw new Error('Policy hash mismatch - possible tampering');
}
```

### Size Limits

Ensure policy text does not exceed 8192 bytes to prevent resource exhaustion:

```javascript
if (policy.text.length > 8192) {
  throw new Error('Policy exceeds maximum size limit');
}
```

### Content Validation

Validate that policy content matches the expected schema:

```javascript
// Using the policy schema
const isValid = ajv.validate(policySchema, policy);
if (!isValid) {
  throw new Error('Policy does not match schema');
}
```

## Error Handling

### Common Errors

- `PolicyNotFoundError`: Policy with specified hash or ID not found
- `HashMismatchError`: Computed hash does not match provided hash
- `ValidationError`: Policy does not match schema
- `SizeLimitError`: Policy exceeds maximum size

### Retry Logic

Implement appropriate retry logic for network requests:

```javascript
const MAX_RETRIES = 3;
const RETRY_DELAY = 1000; // 1 second

async function resolvePolicyWithRetry(hash, retries = 0) {
  try {
    return await resolvePolicy({ hash });
  } catch (error) {
    if (retries < MAX_RETRIES && error.isNetworkError) {
      await sleep(RETRY_DELAY * Math.pow(2, retries)); // Exponential backoff
      return resolvePolicyWithRetry(hash, retries + 1);
    }
    throw error;
  }
}
```

## Testing

### Unit Tests

Test your integration with example policies:

```javascript
// Using the example policies in policies/examples/
const examplePolicy = require('../policies/examples/minimal/en.yaml');

test('should validate example policy', async () => {
  const result = await validator.validate({
    action: 'minimal_test',
    policy: examplePolicy
 });
  expect(result.compliant).toBe(true);
});
```

### Integration Tests

Test with actual OPR endpoints:

```javascript
test('should resolve real policy from registry', async () => {
  const policy = await resolvePolicy({
    hash: 'a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2'
  });
  expect(policy.valid).toBe(true);
});
```

## Performance Considerations

### Caching

Cache resolved policies to avoid repeated network requests:

```javascript
const policyCache = new Map();

async function getCachedPolicy(hash) {
  if (policyCache.has(hash)) {
    return policyCache.get(hash);
  }
  
  const policy = await resolvePolicy({ hash });
  policyCache.set(hash, policy);
  return policy;
}
```

### Batch Requests

When possible, resolve multiple policies in a single request:

```javascript
// Instead of multiple requests
const policies = await Promise.all([
  resolvePolicy({ hash: hash1 }),
  resolvePolicy({ hash: hash2 }),
  resolvePolicy({ hash: hash3 })
]);

// Consider a batch endpoint if available
const policies = await resolvePolicies([hash1, hash2, hash3]);
```

## Offline Operation

### Pre-loading Policies

For offline operation, pre-load policies during system setup:

```javascript
// Load policies from a bundled file
const bundledPolicies = require('./bundled-policies.json');

// Add to local cache
bundledPolicies.forEach(policy => {
  policyCache.set(policy.hash, policy);
});
```

### Fallback Policies

Define fallback policies for critical functions:

```javascript
const FALLBACK_POLICIES = {
  safety: {
    hash: 'fallback_safety_hash',
    text: 'System must not cause harm to users or systems'
  },
  privacy: {
    hash: 'fallback_privacy_hash', 
    text: 'Personal data must not be accessed without authorization'
  }
};
```

## Migration Guide

### From Earlier Versions

When upgrading from earlier versions of OPR integration:

1. Update client library to latest version
2. Update policy hash references if they've changed
3. Review any custom validation logic against new schema
4. Test all integration points with new version

## Troubleshooting

### Debugging Policy Validation

Enable debug logging to see validation details:

```javascript
const validator = new PolicyValidator(policies, { debug: true });
```

### Common Issues

- **Hash mismatch**: Verify the policy text hasn't been modified
- **Schema validation failure**: Check that policy follows schema exactly
- **Network timeout**: Implement appropriate retry logic
- **Size limit exceeded**: Ensure policies are concise and focused
