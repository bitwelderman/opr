#!/usr/bin/env python3
"""
OPR Policy Validator

Validates policy files against schema and business rules.
"""

import os
import sys
import yaml
import json
import hashlib
from pathlib import Path
from jsonschema import validate, ValidationError
from typing import Dict, List, Any

def load_schema(schema_path: str) -> Dict:
    """Load JSON schema from file."""
    with open(schema_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def validate_policy_file(policy_path: str, schema: Dict) -> Dict[str, Any]:
    """Validate a single policy file against schema and business rules."""
    with open(policy_path, 'r', encoding='utf-8') as f:
        policy = yaml.safe_load(f)
    
    # Validate against schema
    try:
        validate(instance=policy, schema=schema)
    except ValidationError as e:
        return {
            'valid': False,
            'error': f'Schema validation failed: {e.message}',
            'path': policy_path
        }
    
    # Validate size limit
    if len(policy['policy'].encode('utf-8')) > 8192:
        return {
            'valid': False,
            'error': 'Policy exceeds maximum size of 8192 bytes',
            'path': policy_path
        }
    
    # Validate language code format
    if not policy['language'] or not isinstance(policy['language'], str):
        return {
            'valid': False,
            'error': 'Language field is required and must be a string',
            'path': policy_path
        }
    
    return {
        'valid': True,
        'policy': policy,
        'path': policy_path
    }

def validate_meta_file(meta_path: str, schema: Dict) -> Dict[str, Any]:
    """Validate a meta file against schema."""
    with open(meta_path, 'r', encoding='utf-8') as f:
        meta = yaml.safe_load(f)
    
    # Validate against schema
    try:
        validate(instance=meta, schema=schema)
    except ValidationError as e:
        return {
            'valid': False,
            'error': f'Meta schema validation failed: {e.message}',
            'path': meta_path
        }
    
    return {
        'valid': True,
        'meta': meta,
        'path': meta_path
    }

def find_policy_files(root_dir: str) -> List[str]:
    """Find all policy files in the directory tree."""
    policy_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.yaml') and file != '_meta.yaml':
                policy_files.append(os.path.join(root, file))
    return policy_files

def find_meta_files(root_dir: str) -> List[str]:
    """Find all meta files in the directory tree."""
    meta_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file == '_meta.yaml':
                meta_files.append(os.path.join(root, file))
    return meta_files

def validate_all_policies(policies_dir: str, schema_dir: str) -> Dict[str, Any]:
    """Validate all policy files in the directory."""
    policy_schema = load_schema(os.path.join(schema_dir, 'policy.schema.yaml'))
    meta_schema = load_schema(os.path.join(schema_dir, 'meta.schema.yaml'))
    
    policy_files = find_policy_files(policies_dir)
    meta_files = find_meta_files(policies_dir)
    
    results = {
        'policies': [],
        'metas': [],
        'summary': {
            'total_policies': len(policy_files),
            'valid_policies': 0,
            'invalid_policies': 0,
            'total_metas': len(meta_files),
            'valid_metas': 0,
            'invalid_metas': 0
        }
    }
    
    # Validate policy files
    for policy_path in policy_files:
        result = validate_policy_file(policy_path, policy_schema)
        results['policies'].append(result)
        if result['valid']:
            results['summary']['valid_policies'] += 1
        else:
            results['summary']['invalid_policies'] += 1
    
    # Validate meta files
    for meta_path in meta_files:
        result = validate_meta_file(meta_path, meta_schema)
        results['metas'].append(result)
        if result['valid']:
            results['summary']['valid_metas'] += 1
        else:
            results['summary']['invalid_metas'] += 1
    
    return results

def calculate_hash(policy_text: str) -> str:
    """Calculate SHA-256 hash of policy text (UTF-8 encoded)."""
    return hashlib.sha256(policy_text.strip().encode('utf-8')).hexdigest()

def generate_hashes(policies_dir: str) -> Dict[str, str]:
    """Generate hashes for all policy files."""
    hashes = {}
    policy_files = find_policy_files(policies_dir)
    
    for policy_path in policy_files:
        with open(policy_path, 'r', encoding='utf-8') as f:
            policy = yaml.safe_load(f)
        
        # Calculate hash from the policy field
        hash_val = calculate_hash(policy['policy'])
        hashes[hash_val] = policy_path.replace(policies_dir, '').lstrip('/')
    
    return hashes

def update_canonical_hashes(policies_dir: str):
    """Update canonical_hash fields in policy files."""
    policy_files = find_policy_files(policies_dir)
    
    for policy_path in policy_files:
        with open(policy_path, 'r', encoding='utf-8') as f:
            policy = yaml.safe_load(f)
        
        # Calculate hash from the policy field
        hash_val = calculate_hash(policy['policy'])
        
        # Update the policy with the hash
        policy['canonical_hash'] = hash_val
        
        # Write back to file
        with open(policy_path, 'w', encoding='utf-8') as f:
            yaml.dump(policy, f, default_flow_style=False, allow_unicode=True)

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python validate.py <command> [options]")
        print("Commands:")
        print(" validate    - Validate all policies")
        print("  hash        - Generate hashes for all policies")
        print("  update      - Update canonical_hash fields in all policies")
        print(" check       - Validate and check if hashes are up to date")
        return 1
    
    command = sys.argv[1]
    policies_dir = "policies"
    schema_dir = "schema"
    
    if command == "validate":
        results = validate_all_policies(policies_dir, schema_dir)
        
        print(f"Validation Results:")
        print(f"  Policies: {results['summary']['valid_policies']}/{results['summary']['total_policies']} valid")
        print(f"  Metas: {results['summary']['valid_metas']}/{results['summary']['total_metas']} valid")
        
        if results['summary']['invalid_policies'] > 0 or results['summary']['invalid_metas'] > 0:
            print("\nInvalid files:")
            for result in results['policies'] + results['metas']:
                if not result['valid']:
                    print(f" {result['path']}: {result['error']}")
            return 1
        else:
            print("All files are valid!")
            return 0
    
    elif command == "hash":
        hashes = generate_hashes(policies_dir)
        for hash_val, path in hashes.items():
            print(f"{hash_val} {path}")
        return 0
    
    elif command == "update":
        update_canonical_hashes(policies_dir)
        print("Canonical hashes updated successfully!")
        return 0
    
    elif command == "check":
        # First validate
        results = validate_all_policies(policies_dir, schema_dir)
        
        if results['summary']['invalid_policies'] > 0 or results['summary']['invalid_metas'] > 0:
            print("Some files are invalid. Please fix them first.")
            return 1
        
        # Then check if hashes are up to date
        policy_files = find_policy_files(policies_dir)
        all_up_to_date = True
        
        for policy_path in policy_files:
            with open(policy_path, 'r', encoding='utf-8') as f:
                policy = yaml.safe_load(f)
            
            expected_hash = calculate_hash(policy['policy'])
            current_hash = policy.get('canonical_hash', '')
            
            if expected_hash != current_hash:
                print(f"Hash mismatch in {policy_path}: expected {expected_hash}, got {current_hash}")
                all_up_to_date = False
        
        if all_up_to_date:
            print("All hashes are up to date!")
            return 0
        else:
            print("Some hashes are out of date. Run 'python validate.py update' to fix.")
            return 1
    
    else:
        print(f"Unknown command: {command}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
