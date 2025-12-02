# OPR Validation System

The Open Policy Repository includes a flexible validation system that allows policies to include structured validation rules. This enables automated verification of compliance with policy requirements.

## Validation Rule Structure

Each validation rule follows this structure:

```yaml
validation_rule:
  type: string          # Type of validation (required)
  pattern: string       # For regex type, the pattern to match against
  applies_to: string    # What the validation rule applies to
  schema: object        # For schema types, the schema definition
  config: object        # For linter types, the configuration
```

## Validation Types

### 1. Regex Validation
For text pattern matching:

```yaml
validation_rule:
 type: regex
 pattern: "^[A-Z][a-z]*$"
  applies_to: "personal_name_field"
  comment: "Ensure names are capitalized properly"
```

### 2. JSON Schema Validation
For JSON data validation:

```yaml
validation_rule:
 type: json_schema
  applies_to: "user_profile"
  schema:
    type: object
    properties:
      name:
        type: string
      age:
        type: number
        minimum: 0
    required: ["name"]
```

### 3. XML Schema Validation
For XML data validation:

```yaml
validation_rule:
  type: xml_schema
 applies_to: "configuration_file"
  schema: |
    <xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
      <xs:element name="config">
        <xs:complexType>
          <xs:sequence>
            <xs:element name="setting" type="xs:string"/>
          </xs:sequence>
        </xs:complexType>
      </xs:element>
    </xs:schema>
```

### 4. Semgrep Validation
For code pattern matching:

```yaml
validation_rule:
  type: semgrep
  applies_to: "source_code"
  config:
    rules:
      - id: "no-hardcoded-credentials"
        pattern: "password = '...'"
        message: "Hardcoded password detected"
        severity: "ERROR"
```

### 5. ESLint Validation
For JavaScript/TypeScript code validation:

```yaml
validation_rule:
  type: eslint
  applies_to: "javascript_code"
  config:
    rules:
      no-console: "error"
      semi: ["error", "always"]
```

### 6. Custom Validation
For specialized validation logic:

```yaml
validation_rule:
  type: custom
  applies_to: "special_format"
  config:
    validator: "custom_validator_name"
    parameters:
      threshold: 0.8
      algorithm: "similarity_check"
```

## Integration with Policies

Validation rules can be included in any policy file:

```yaml
language: en
text: |
  All user names must be properly capitalized.
canonical_hash: ""
comment: "Enforce proper capitalization in user names"
ai_generated: false
authors:
  - "@anonymous"
validation_rule:
  type: regex
  pattern: "^[A-Z][a-z]+( [A-Z][a-z]+)*$"
  applies_to: "user_display_name"
```

## Validation Execution

The validation system works as follows:

1. Policy with validation rule is retrieved
2. Appropriate validation engine is selected based on rule type
3. Validation is applied to the target specified in `applies_to`
4. Result is returned (pass/fail + details)

## Security Considerations

- Validation rules are executed in isolated environments
- Regex patterns are subject to timeout limits to prevent ReDoS attacks
- Schema validation is limited to prevent billion-laughs attacks
- Custom validators must be explicitly allowed by system configuration

## Client Library Support

OPR client libraries provide validation functions:

```javascript
// JavaScript example
const result = await validator.validateWithPolicy(policy, targetData);
if (result.valid) {
  console.log("Data complies with policy");
} else {
  console.log("Validation failed:", result.errors);
}
```

```python
# Python example
result = validator.validate_with_policy(policy, target_data)
if result.valid:
    print("Data complies with policy")
else:
    print(f"Validation failed: {result.errors}")
```

## Best Practices

1. Always specify what the validation applies to with `applies_to`
2. Use specific patterns/validators to avoid false positives
3. Test validation rules thoroughly before deployment
4. Include helpful error messages in validation configurations
5. Consider performance implications of complex validations
